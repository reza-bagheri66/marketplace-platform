"""Foundation checks for Django setup and the approved app boundaries."""

import ast
from importlib.util import resolve_name
from pathlib import Path
import unittest

from django.apps import apps
from django.conf import settings
from django.db import connections, transaction


PROJECT_ROOT = Path(__file__).resolve().parents[3]
APP_NAMES = {
    "accounts",
    "advertising",
    "audit",
    "b2b",
    "cart",
    "catalog",
    "commerce",
    "common",
    "geo",
    "inventory",
    "logistics",
    "measurement",
    "media_assets",
    "notifications",
    "orders",
    "organizations",
    "payments",
    "platform_accounting",
    "platform_promotions",
    "pos",
    "pricing",
    "returns",
    "reviews",
    "search",
    "settlements",
    "store_promotion",
    "stores",
    "support",
    "verification",
}


def _package_for(path):
    relative = path.relative_to(PROJECT_ROOT)
    return ".".join(relative.parts[:-1])


def _source_owner(path):
    relative = path.relative_to(PROJECT_ROOT)
    if len(relative.parts) > 1 and relative.parts[0] == "apps":
        app_name = relative.parts[1]
        if app_name in APP_NAMES:
            return ("common" if app_name == "common" else "domain"), app_name
    if relative.parts[0] == "core":
        return "core", "core"
    return None, None


def _module_for(path):
    relative = path.relative_to(PROJECT_ROOT)
    parts = list(relative.parts)
    if parts[-1] == "__init__.py":
        parts.pop()
    else:
        parts[-1] = Path(parts[-1]).stem
    return ".".join(parts)


def _resolve_imports(path, tree):
    for imported, _is_wildcard in _import_targets(path, tree):
        yield imported


def _import_targets(path, tree):
    package = _package_for(path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name, False
        elif isinstance(node, ast.ImportFrom):
            try:
                module = (
                    resolve_name("." * node.level + (node.module or ""), package)
                    if node.level
                    else node.module or ""
                )
            except ImportError:
                continue
            if module:
                yield module, False
            for alias in node.names:
                if alias.name == "*":
                    if module:
                        yield module, True
                else:
                    yield f"{module}.{alias.name}" if module else alias.name, False


def _module_dependency_graph(sources):
    module_names = {_module_for(path) for path in sources}
    graph = {module_name: set() for module_name in module_names}
    for path, source in sources.items():
        source_module = _module_for(path)
        tree = ast.parse(source, filename=str(path))
        for imported in _resolve_imports(path, tree):
            if imported in module_names and imported != source_module:
                graph[source_module].add(imported)
    return graph


def _private_app_module(source_app, imported):
    parts = imported.split(".")
    if (
        len(parts) > 2
        and parts[0] == "apps"
        and parts[1] in APP_NAMES
        and parts[1] != source_app
        and parts[2] in {"models", "repositories"}
    ):
        return ".".join(parts[:3])
    return None


def _is_private_app_target(source_app, imported):
    return _private_app_module(source_app, imported) is not None


def _dependency_findings(sources):
    graph = {name: set() for name in APP_NAMES}
    forbidden_core_common = []
    private_cross_app_imports = set()
    ambiguous_cross_app_wildcards = set()
    source_paths = list(sources)
    module_graph = _module_dependency_graph(sources)
    for path in source_paths:
        owner_kind, owner_name = _source_owner(path)
        tree = ast.parse(sources[path], filename=str(path))
        for imported, is_wildcard in _import_targets(path, tree):
            parts = imported.split(".")
            target_app = parts[1] if len(parts) > 1 and parts[0] == "apps" else None
            if owner_kind is None or target_app not in APP_NAMES:
                continue
            if owner_kind in {"core", "common"} and target_app != "common":
                forbidden_core_common.append(
                    f"{path.relative_to(PROJECT_ROOT)} -> {imported}"
                )
            if owner_kind == "domain" and owner_name != target_app:
                graph[owner_name].add(target_app)
                private_module = _private_app_module(owner_name, imported)
                if private_module:
                    private_cross_app_imports.add(
                        f"{path.relative_to(PROJECT_ROOT)} -> {private_module}"
                    )
                elif is_wildcard and len(parts) == 2:
                    ambiguous_cross_app_wildcards.add(
                        f"{path.relative_to(PROJECT_ROOT)} -> {imported}"
                    )
    return (
        graph,
        module_graph,
        sorted(forbidden_core_common),
        sorted(private_cross_app_imports),
        sorted(ambiguous_cross_app_wildcards),
    )


def _scan_dependencies():
    source_paths = [
        path
        for path in (PROJECT_ROOT / "apps").rglob("*.py")
        if "tests" not in path.relative_to(PROJECT_ROOT).parts
    ]
    source_paths += list((PROJECT_ROOT / "core").rglob("*.py"))
    source_paths += list((PROJECT_ROOT / "config").rglob("*.py"))
    source_paths.append(PROJECT_ROOT / "manage.py")
    sources = {
        path: path.read_text(encoding="utf-8") for path in source_paths
    }
    return _dependency_findings(sources)


def _find_cycles(graph):
    cycles = []
    state = {}
    stack = []

    def visit(node):
        state[node] = 1
        stack.append(node)
        for dependency in sorted(graph[node]):
            if state.get(dependency, 0) == 0:
                visit(dependency)
            elif state[dependency] == 1:
                start = stack.index(dependency)
                cycle = tuple(stack[start:] + [dependency])
                if cycle not in cycles:
                    cycles.append(cycle)
        stack.pop()
        state[node] = 2

    for node in sorted(graph):
        if state.get(node, 0) == 0:
            visit(node)
    return cycles


def _mutual_dependencies(graph):
    return [
        (left, right)
        for left in sorted(graph)
        for right in sorted(graph[left])
        if left < right and left in graph[right]
    ]


class DjangoFoundationTests(unittest.TestCase):
    def test_project_settings_and_entrypoints_are_configured(self):
        self.assertEqual(settings.ROOT_URLCONF, "config.urls")
        self.assertEqual(settings.ASGI_APPLICATION, "config.asgi.application")
        self.assertEqual(settings.WSGI_APPLICATION, "config.wsgi.application")
        self.assertEqual(
            settings.DATABASES["default"]["ENGINE"],
            "django.db.backends.postgresql",
        )
        import config.asgi
        import config.wsgi

        self.assertIsNotNone(config.asgi.application)
        self.assertIsNotNone(config.wsgi.application)

    def test_all_approved_apps_are_registered_once(self):
        registered = [
            config.name.removeprefix("apps.")
            for config in apps.get_app_configs()
            if config.name.startswith("apps.")
        ]
        self.assertEqual(len(registered), len(APP_NAMES))
        self.assertEqual(set(registered), APP_NAMES)


class DependencyBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (
            cls.graph,
            cls.module_graph,
            cls.forbidden_core_common,
            cls.private_imports,
            cls.ambiguous_wildcards,
        ) = _scan_dependencies()

    def test_core_and_common_do_not_import_domain_apps(self):
        self.assertEqual(self.forbidden_core_common, [])

    def test_domain_apps_do_not_import_private_models_or_repositories(self):
        self.assertEqual(self.private_imports, [])

    def test_domain_dependency_graph_has_no_cycles(self):
        cycles = _find_cycles(self.graph)
        mutual = _mutual_dependencies(self.graph)
        self.assertEqual(cycles, [], f"cycles={cycles}; mutual_dependencies={mutual}")

    def test_python_module_import_graph_has_no_cycles(self):
        cycles = _find_cycles(self.module_graph)
        self.assertEqual(cycles, [], f"module_import_cycles={cycles}")

    def test_cycle_detector_finds_a_mutual_dependency(self):
        graph = {"accounts": {"stores"}, "stores": {"accounts"}}
        self.assertEqual(
            _find_cycles(graph), [("accounts", "stores", "accounts")]
        )
        self.assertEqual(_mutual_dependencies(graph), [("accounts", "stores")])

    def test_relative_imports_detect_direct_and_indirect_module_cycles(self):
        alpha = PROJECT_ROOT / "apps/accounts/alpha.py"
        beta = PROJECT_ROOT / "apps/accounts/beta.py"
        gamma = PROJECT_ROOT / "apps/accounts/gamma.py"
        graph = _module_dependency_graph(
            {
                alpha: "from . import beta\n",
                beta: "from .gamma import value\n",
                gamma: "from .alpha import value\n",
            }
        )
        self.assertEqual(
            _find_cycles(graph),
            [
                (
                    "apps.accounts.alpha",
                    "apps.accounts.beta",
                    "apps.accounts.gamma",
                    "apps.accounts.alpha",
                )
            ],
        )

    def test_external_imports_do_not_create_project_dependencies(self):
        source = PROJECT_ROOT / "apps/accounts/client.py"
        graph = _module_dependency_graph(
            {
                source: (
                    "import requests\n"
                    "from django.apps import AppConfig\n"
                    "from external_package import *\n"
                ),
            }
        )
        self.assertEqual(graph, {"apps.accounts.client": set()})

    def test_relative_imports_resolve_to_the_containing_app(self):
        path = PROJECT_ROOT / "apps/accounts/consumer.py"
        tree = ast.parse("from . import local\nfrom .. import stores\n")
        imports = set(_resolve_imports(path, tree))
        self.assertIn("apps.accounts.local", imports)
        self.assertIn("apps.stores", imports)

    def test_wildcard_private_model_import_is_detected(self):
        source = PROJECT_ROOT / "apps/accounts/consumer.py"
        tree = ast.parse("from apps.stores.models import *\n")
        imported_targets = list(_import_targets(source, tree))
        self.assertIn(("apps.stores.models", True), imported_targets)
        self.assertTrue(_is_private_app_target("accounts", imported_targets[-1][0]))
        self.assertTrue(
            _is_private_app_target("accounts", "apps.settlements.repositories.ledger")
        )
        self.assertFalse(_is_private_app_target("accounts", "apps.accounts.models"))
        self.assertFalse(_is_private_app_target("accounts", "apps_external.models"))

    def test_dependency_scan_reports_private_and_ambiguous_imports_only(self):
        account_source = PROJECT_ROOT / "apps/accounts/consumer.py"
        account_init = PROJECT_ROOT / "apps/accounts/__init__.py"
        stores_init = PROJECT_ROOT / "apps/stores/__init__.py"
        stores_models = PROJECT_ROOT / "apps/stores/models.py"
        stores_repositories = PROJECT_ROOT / "apps/stores/repositories.py"
        common_source = PROJECT_ROOT / "apps/common/formatting.py"
        core_source = PROJECT_ROOT / "core/bootstrap.py"
        sources = {
            account_source: (
                "from apps.stores.models import *\n"
                "from apps.stores import *\n"
                "from apps.stores import models as store_models\n"
                "from apps.settlements.repositories import LedgerRepository\n"
                "import requests\n"
            ),
            account_init: "",
            stores_init: "",
            stores_models: "class Store: pass\n",
            stores_repositories: "class StoreRepository: pass\n",
            common_source: "import apps.stores.apps\n",
            core_source: "import apps.accounts.apps\n",
        }
        graph, _module_graph, core_common, private, ambiguous = (
            _dependency_findings(sources)
        )
        self.assertEqual(graph["accounts"], {"settlements", "stores"})
        self.assertEqual(
            core_common,
            [
                "apps/common/formatting.py -> apps.stores.apps",
                "core/bootstrap.py -> apps.accounts.apps",
            ],
        )
        self.assertEqual(
            private,
            [
                "apps/accounts/consumer.py -> apps.settlements.repositories",
                "apps/accounts/consumer.py -> apps.stores.models",
            ],
        )
        self.assertEqual(
            ambiguous, ["apps/accounts/consumer.py -> apps.stores"]
        )


class ReadOnlyDatabaseConnectionTests(unittest.TestCase):
    def test_postgresql_accepts_read_only_query(self):
        connection = connections["default"]
        self.assertEqual(connection.vendor, "postgresql")
        with transaction.atomic(using="default"):
            with connection.cursor() as cursor:
                cursor.execute("SET TRANSACTION READ ONLY")
                cursor.execute("SELECT 1")
                self.assertEqual(cursor.fetchone()[0], 1)


def dependency_report():
    """Return the detected package dependency edges for diagnostics."""
    graph, module_graph, forbidden, private, ambiguous = _scan_dependencies()
    return {
        "edges": {name: sorted(edges) for name, edges in sorted(graph.items()) if edges},
        "cycles": _find_cycles(graph),
        "module_import_cycles": _find_cycles(module_graph),
        "mutual_dependencies": _mutual_dependencies(graph),
        "core_common_violations": forbidden,
        "private_imports": private,
        "ambiguous_cross_app_wildcards": ambiguous,
    }
