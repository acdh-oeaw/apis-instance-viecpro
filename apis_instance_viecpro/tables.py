import django_tables2 as tables
from apis_core.generic.tables import CustomTemplateColumn, GenericTable
from apis_core.relations.tables import RelationsListTable
from django.db.models import OuterRef, Subquery

from apis_instance_viecpro.models import Event, Institution, Person, Place


class ReferenceColumn(CustomTemplateColumn):
    template_name = "columns/reference.html"


class EntityRelationsTable(RelationsListTable):
    start = tables.Column(order_by="start_date_sort")
    end = tables.Column(order_by="end_date_sort")
    ampel = tables.TemplateColumn(template_name="columns/relation_ampel.html")

    class Meta(RelationsListTable.Meta):
        sequence = RelationsListTable.Meta.sequence


class EntityTable(GenericTable):
    ampel_value = tables.TemplateColumn(template_name="columns/ampel.html")


class PersonTable(EntityTable):
    date_of_birth = tables.Column(order_by="date_of_birth_date_sort")
    date_of_death = tables.Column(order_by="date_of_death_date_sort")


class InstitutionTable(EntityTable):
    start = tables.Column(order_by="start_date_sort")
    end = tables.Column(order_by="end_date_sort")


class EventTable(EntityTable):
    start = tables.Column(order_by="start_date_sort")
    end = tables.Column(order_by="end_date_sort")


class PlaceTable(EntityTable):
    start = tables.Column(order_by="start_date_sort")
    end = tables.Column(order_by="end_date_sort")


class PersonPersonRelationTable(GenericTable):
    """
    Override the Person/Person table so that we can have surname columns and
    sort by them
    """

    subj_surname = tables.Column(empty_values=())
    obj_surname = tables.Column(empty_values=())

    def render_subj_surname(self, value, record):
        return record.subj.surname

    def order_subj_surname(self, queryset, is_descending=False):
        queryset = queryset.annotate(
            subj_surname=Subquery(
                Person.objects.filter(pk=OuterRef("subj_object_id")).values("surname")[
                    :1
                ]
            )
        )
        queryset = queryset.order_by(("-" if is_descending else "") + "subj_surname")
        return queryset, True

    def render_obj_surname(self, value, record):
        return record.obj.surname

    def order_obj_surname(self, queryset, is_descending=False):
        queryset = queryset.annotate(
            obj_surname=Subquery(
                Person.objects.filter(pk=OuterRef("obj_object_id")).values("surname")[
                    :1
                ]
            )
        )
        queryset = queryset.order_by(("-" if is_descending else "") + "obj_surname")
        return queryset, True


class PersonInstitutionRelationTable(GenericTable):
    """
    Override the Person/Institution table so that we can have surname and
    label columns sort by them
    """

    subj_surname = tables.Column(empty_values=())
    obj_label = tables.Column(empty_values=())

    def render_subj_surname(self, value, record):
        return record.subj.surname

    def order_subj_surname(self, queryset, is_descending=False):
        queryset = queryset.annotate(
            subj_surname=Subquery(
                Person.objects.filter(pk=OuterRef("subj_object_id")).values("surname")[
                    :1
                ]
            )
        )
        queryset = queryset.order_by(("-" if is_descending else "") + "subj_surname")
        return queryset, True

    def render_obj_label(self, value, record):
        return record.obj.label

    def order_obj_label(self, queryset, is_descending=False):
        queryset = queryset.annotate(
            obj_label=Subquery(
                Institution.objects.filter(pk=OuterRef("obj_object_id")).values(
                    "label"
                )[:1]
            )
        )
        queryset = queryset.order_by(("-" if is_descending else "") + "obj_label")
        return queryset, True


class PersonPlaceRelationTable(GenericTable):
    """
    Override the Person/Place table so that we can have surname and
    label columns sort by them
    """

    subj_surname = tables.Column(empty_values=())
    obj_label = tables.Column(empty_values=())

    def render_subj_surname(self, value, record):
        return record.subj.surname

    def order_subj_surname(self, queryset, is_descending=False):
        queryset = queryset.annotate(
            subj_surname=Subquery(
                Person.objects.filter(pk=OuterRef("subj_object_id")).values("surname")[
                    :1
                ]
            )
        )
        queryset = queryset.order_by(("-" if is_descending else "") + "subj_surname")
        return queryset, True

    def render_obj_label(self, value, record):
        return record.obj.label

    def order_obj_label(self, queryset, is_descending=False):
        queryset = queryset.annotate(
            obj_label=Subquery(
                Place.objects.filter(pk=OuterRef("obj_object_id")).values("label")[:1]
            )
        )
        queryset = queryset.order_by(("-" if is_descending else "") + "obj_label")
        return queryset, True


class PersonEventRelationTable(GenericTable):
    """
    Override the Person/Event table so that we can have surname and
    name columns sort by them
    """

    subj_surname = tables.Column(empty_values=())
    obj_name = tables.Column(empty_values=())

    def render_subj_surname(self, value, record):
        return record.subj.surname

    def order_subj_surname(self, queryset, is_descending=False):
        queryset = queryset.annotate(
            subj_surname=Subquery(
                Person.objects.filter(pk=OuterRef("subj_object_id")).values("surname")[
                    :1
                ]
            )
        )
        queryset = queryset.order_by(("-" if is_descending else "") + "subj_surname")
        return queryset, True

    def render_obj_name(self, value, record):
        return record.obj.name

    def order_obj_name(self, queryset, is_descending=False):
        queryset = queryset.annotate(
            obj_name=Subquery(
                Event.objects.filter(pk=OuterRef("obj_object_id")).values("name")[:1]
            )
        )
        queryset = queryset.order_by(("-" if is_descending else "") + "obj_name")
        return queryset, True
