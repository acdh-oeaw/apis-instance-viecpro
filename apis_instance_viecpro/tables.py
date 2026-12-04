import django_tables2 as tables
from apis_core.generic.tables import CustomTemplateColumn, GenericTable
from apis_core.relations.tables import RelationsListTable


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
    Override the Person/Person table so that we can have linked & labeled annotation columns
    """

    subj_surname = tables.Column(
        verbose_name="Subject Surname",
        linkify=lambda record: record.subj.get_absolute_url(),
    )
    subj_forename = tables.Column(
        verbose_name="Subject Forename",
        linkify=lambda record: record.subj.get_absolute_url(),
    )
    obj_surname = tables.Column(
        verbose_name="Object Surname",
        linkify=lambda record: record.obj.get_absolute_url(),
    )
    obj_forename = tables.Column(
        verbose_name="Object Forename",
        linkify=lambda record: record.obj.get_absolute_url(),
    )


class PersonInstitutionRelationTable(GenericTable):
    """
    Override the Person/Institution table so that we can have linked & labeled annotation columns
    """

    subj_surname = tables.Column(
        verbose_name="Subject Surname",
        linkify=lambda record: record.subj.get_absolute_url(),
    )
    subj_forename = tables.Column(
        verbose_name="Subject Forename",
        linkify=lambda record: record.subj.get_absolute_url(),
    )
    obj_label = tables.Column(
        verbose_name="Object Label",
        linkify=lambda record: record.obj.get_absolute_url(),
    )


class PersonPlaceRelationTable(GenericTable):
    """
    Override the Person/Place table so that we can have linked & labeled annotations columns
    """

    subj_surname = tables.Column(
        verbose_name="Subject Surname",
        linkify=lambda record: record.subj.get_absolute_url(),
    )
    subj_forename = tables.Column(
        verbose_name="Subject Forename",
        linkify=lambda record: record.subj.get_absolute_url(),
    )
    obj_label = tables.Column(
        verbose_name="Object Label",
        linkify=lambda record: record.obj.get_absolute_url(),
    )


class PersonEventRelationTable(GenericTable):
    """
    Override the Person/Event table so that we can have linked & labeled annotation columns
    """

    subj_surname = tables.Column(
        verbose_name="Subject Surname",
        linkify=lambda record: record.subj.get_absolute_url(),
    )
    subj_forename = tables.Column(
        verbose_name="Subject Forename",
        linkify=lambda record: record.subj.get_absolute_url(),
    )
    obj_label = tables.Column(
        verbose_name="Object Label",
        linkify=lambda record: record.obj.get_absolute_url(),
    )
