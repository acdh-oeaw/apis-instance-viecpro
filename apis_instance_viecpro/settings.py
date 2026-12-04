# 'INSTALLED_APPS' may be undefined, or defined from star imports: apis_acdhch_default_settings.settings
import os

from apis_acdhch_default_settings.settings import *

if "apis_ontology" in INSTALLED_APPS:
    INSTALLED_APPS.remove("apis_ontology")
INSTALLED_APPS.insert(0, "apis_instance_viecpro")
INSTALLED_APPS += ["simple_history"]
INSTALLED_APPS += ["django_interval"]
INSTALLED_APPS += ["apis_bibsonomy"]
INSTALLED_APPS += ["django_json_editor_field"]
INSTALLED_APPS += ["django_grouper"]
INSTALLED_APPS += ["django_tlp"]

ROOT_URLCONF = "apis_instance_viecpro.urls"

LANGUAGE_CODE = "de"

APIS_BIBSONOMY = [
    {
        "type": "zotero",
        "url": "https://api.zotero.org",
        "user": os.environ.get("APIS_BIBSONOMY_USER"),
        "API key": os.environ.get("APIS_BIBSONOMY_API_KEY"),
        "group": os.environ.get("APIS_BIBSONOMY_GROUP"),
    }
]

if db_url := os.environ.get("OLD_DATABASE_URL", ""):
    print("Connecting to OLD_DATABASE_URL")
    DATABASES["old"] = dj_database_url.parse(db_url)

ADDITIONAL_MODULE_LOOKUP_PATHS = ["apis_instance_viecpro"]


def custom_group_filter(queryset, request):
    from apis_core.generic.filtersets import GenericFilterSet
    from apis_core.generic.helpers import first_member_match, module_paths
    from django_filters.filterset import filterset_factory

    filterset_modules = module_paths(
        queryset.model, path="filtersets", suffix="FilterSet"
    )
    filterset_class = first_member_match(filterset_modules, GenericFilterSet)
    filterset = filterset_factory(queryset.model, filterset_class)
    filtered_data = filterset(request.GET, queryset=queryset, prefix="filterset").qs
    return filtered_data.filter(grouped_into__isnull=True)


GROUP_FILTER = custom_group_filter

FIELDS_OF_ACTIVITY = [
    "betreuende, lehrende & geistliche Tätigkeit",
    "verwaltende Tätigkeit (z.T. mit Leitungs- & Beratungskompetenz)",
    "medizinische & körpernahe Tätigkeit",
    "musikalische Tätigkeit",
    "logistische Tätigkeit",
    "kontrollierende Tätigkeit",
    "jagende Tätigkeit",
    "dienende Tätigkeit",
    "versorgende Tätigkeit",
    "assistierende Tätigkeit (z.T. mit Anwartschaft)",
    "juristische Tätigkeit",
    "sonstige Tätigkeit",
    "gestaltende & technische Tätigkeit",
    "gesellige & repräsentative Tätigkeit",
    "militärische Tätigkeit",
    "vermittelnde Tätigkeit",
]
