# flake8: noqa F405.
# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey has `on_delete` set to the desired behavior.
# DO NOT rename the models, AND don't rename db_table values or field names.
import django.contrib.postgres.fields
from django.contrib.gis.db import models
from hope_country_report.apps.hope.models._base import HopeModel
from hope_country_report.apps.core.storage import get_hope_storage


class Feedback(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    issue_type = models.CharField(null=True)
    description = models.TextField(null=True)
    comments = models.TextField(blank=True, null=True)
    area = models.CharField(null=True)
    language = models.TextField(null=True)
    consent = models.BooleanField(null=True)
    admin2 = models.ForeignKey(
        "Area", on_delete=models.DO_NOTHING, related_name="feedback_admin2", blank=True, null=True
    )
    business_area = models.ForeignKey(
        "BusinessArea", on_delete=models.DO_NOTHING, related_name="feedback_business_area", null=True
    )
    copied_from = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="feedback_copied_from", blank=True, null=True
    )
    household_lookup = models.ForeignKey(
        "Household", on_delete=models.DO_NOTHING, related_name="feedback_household_lookup", blank=True, null=True
    )
    individual_lookup = models.ForeignKey(
        "Individual", on_delete=models.DO_NOTHING, related_name="feedback_individual_lookup", blank=True, null=True
    )
    linked_grievance = models.OneToOneField(
        "Grievanceticket", on_delete=models.DO_NOTHING, related_name="feedback_linked_grievance", blank=True, null=True
    )
    program = models.ForeignKey(
        "Program", on_delete=models.DO_NOTHING, related_name="feedback_program", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "accountability_feedback"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.description)


class Feedbackmessage(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    description = models.TextField(null=True)
    feedback = models.ForeignKey(
        Feedback, on_delete=models.DO_NOTHING, related_name="feedbackmessage_feedback", null=True
    )

    class Meta:
        managed = False
        db_table = "accountability_feedbackmessage"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.description)


class Message(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    title = models.CharField(null=True)
    body = models.TextField(null=True)
    number_of_recipients = models.IntegerField(null=True)
    sampling_type = models.CharField(null=True)
    full_list_arguments = models.JSONField(blank=True, null=True)
    random_sampling_arguments = models.JSONField(blank=True, null=True)
    sample_size = models.IntegerField(null=True)
    business_area = models.ForeignKey(
        "BusinessArea", on_delete=models.DO_NOTHING, related_name="message_business_area", null=True
    )
    copied_from = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="message_copied_from", blank=True, null=True
    )
    program = models.ForeignKey("Program", on_delete=models.DO_NOTHING, related_name="message_program", null=True)
    registration_data_import = models.ForeignKey(
        "DataRegistrationdataimport",
        on_delete=models.DO_NOTHING,
        related_name="message_registration_data_import",
        blank=True,
        null=True,
    )
    payment_plan = models.ForeignKey(
        "PaymentPlan", on_delete=models.DO_NOTHING, related_name="message_payment_plan", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "accountability_message"

    class Tenant:
        tenant_filter_field: str = "__all__"


class MessageHouseholds(HopeModel):
    id = models.BigAutoField(primary_key=True)
    message = models.ForeignKey(
        Message, on_delete=models.DO_NOTHING, related_name="messagehouseholds_message", null=True
    )
    household = models.ForeignKey(
        "Household", on_delete=models.DO_NOTHING, related_name="messagehouseholds_household", null=True
    )

    class Meta:
        managed = False
        db_table = "accountability_message_households"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Survey(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    title = models.CharField(null=True)
    body = models.TextField(null=True)
    category = models.CharField(null=True)
    number_of_recipients = models.IntegerField(null=True)
    sample_file = models.CharField(blank=True, null=True)
    sample_file_generated_at = models.DateTimeField(blank=True, null=True)
    sampling_type = models.CharField(null=True)
    full_list_arguments = models.JSONField(null=True)
    random_sampling_arguments = models.JSONField(null=True)
    sample_size = models.IntegerField(null=True)
    flow_id = models.CharField(blank=True, null=True)
    successful_rapid_pro_calls = models.TextField(null=True)  # This field type is a guess.
    business_area = models.ForeignKey(
        "BusinessArea", on_delete=models.DO_NOTHING, related_name="survey_business_area", null=True
    )
    program = models.ForeignKey("Program", on_delete=models.DO_NOTHING, related_name="survey_program", null=True)
    payment_plan = models.ForeignKey(
        "PaymentPlan", on_delete=models.DO_NOTHING, related_name="survey_payment_plan", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "accountability_survey"

    class Tenant:
        tenant_filter_field: str = "__all__"


class SurveyRecipients(HopeModel):
    id = models.BigAutoField(primary_key=True)
    survey = models.ForeignKey(Survey, on_delete=models.DO_NOTHING, related_name="surveyrecipients_survey", null=True)
    household = models.ForeignKey(
        "Household", on_delete=models.DO_NOTHING, related_name="surveyrecipients_household", null=True
    )

    class Meta:
        managed = False
        db_table = "accountability_survey_recipients"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Organization(HopeModel):
    id = models.BigAutoField(primary_key=True)
    source_id = models.BigIntegerField(null=True)
    name = models.CharField(null=True)
    slug = models.CharField(null=True)
    business_area = models.ForeignKey(
        "BusinessArea", on_delete=models.DO_NOTHING, related_name="organization_business_area", blank=True, null=True
    )
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)

    class Meta:
        managed = False
        db_table = "aurora_organization"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Project(HopeModel):
    id = models.BigAutoField(primary_key=True)
    source_id = models.BigIntegerField(null=True)
    name = models.CharField(null=True)
    organization = models.ForeignKey(
        Organization, on_delete=models.DO_NOTHING, related_name="project_organization", null=True
    )
    programme = models.ForeignKey(
        "Program", on_delete=models.DO_NOTHING, related_name="project_programme", blank=True, null=True
    )
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)

    class Meta:
        managed = False
        db_table = "aurora_project"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Record(HopeModel):
    id = models.BigAutoField(primary_key=True)
    registration = models.IntegerField(null=True)
    timestamp = models.DateTimeField(null=True)
    storage = models.BinaryField(blank=True, null=True)
    ignored = models.BooleanField(blank=True, null=True)
    source_id = models.IntegerField(null=True)
    data = models.JSONField(blank=True, null=True)
    error_message = models.TextField(blank=True, null=True)
    status = models.CharField(blank=True, null=True)
    unique_field = models.CharField(blank=True, null=True)
    size = models.IntegerField(blank=True, null=True)
    counters = models.JSONField(blank=True, null=True)
    fields = models.JSONField(blank=True, null=True)
    files = models.BinaryField(blank=True, null=True)
    index1 = models.CharField(blank=True, null=True)
    index2 = models.CharField(blank=True, null=True)
    index3 = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "aurora_record"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Registration(HopeModel):
    id = models.BigAutoField(primary_key=True)
    source_id = models.BigIntegerField(null=True)
    name = models.CharField(null=True)
    slug = models.CharField(null=True)
    extra = models.JSONField(blank=True, null=True)
    metadata = models.JSONField(blank=True, null=True)
    rdi_policy = models.IntegerField(null=True)
    rdi_parser = models.CharField(blank=True, null=True)
    mapping = models.JSONField(blank=True, null=True)
    private_key = models.TextField(blank=True, null=True)
    project = models.ForeignKey(Project, on_delete=models.DO_NOTHING, related_name="registration_project", null=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)

    class Meta:
        managed = False
        db_table = "aurora_registration"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Changelog(HopeModel):
    id = models.BigAutoField(primary_key=True)
    description = models.TextField(null=True)
    version = models.CharField(null=True)
    active = models.BooleanField(null=True)
    date = models.DateField(null=True)

    class Meta:
        managed = False
        db_table = "changelog_changelog"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.description)


class Asyncjob(HopeModel):
    id = models.BigAutoField(primary_key=True)
    version = models.BigIntegerField(null=True)
    description = models.CharField(blank=True, null=True)
    curr_async_result_id = models.CharField(blank=True, null=True)
    last_async_result_id = models.CharField(blank=True, null=True)
    datetime_created = models.DateTimeField(null=True)
    datetime_queued = models.DateTimeField(blank=True, null=True)
    repeatable = models.BooleanField(null=True)
    celery_history = models.JSONField(null=True)
    local_status = models.CharField(blank=True, null=True)
    group_key = models.CharField(blank=True, null=True)
    type = models.CharField(null=True)
    config = models.JSONField(null=True)
    action = models.CharField(blank=True, null=True)
    sentry_id = models.CharField(blank=True, null=True)
    errors = models.JSONField(null=True)
    program = models.ForeignKey(
        "Program", on_delete=models.DO_NOTHING, related_name="asyncjob_program", blank=True, null=True
    )
    job_name = models.CharField(blank=True, null=True)
    object_id = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "core_asyncjob"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.description)


class BusinessArea(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    code = models.CharField(unique=True, null=True)
    name = models.CharField(null=True)
    long_name = models.CharField(null=True)
    region_code = models.CharField(null=True)
    region_name = models.CharField(null=True)
    rapid_pro_host = models.CharField(blank=True, null=True)
    rapid_pro_payment_verification_token = models.CharField(blank=True, null=True)
    rapid_pro_messages_token = models.CharField(blank=True, null=True)
    rapid_pro_survey_token = models.CharField(blank=True, null=True)
    slug = models.CharField(unique=True, null=True)
    custom_fields = models.JSONField(null=True)
    has_data_sharing_agreement = models.BooleanField(null=True)
    is_split = models.BooleanField(null=True)
    postpone_deduplication = models.BooleanField(null=True)
    deduplication_duplicate_score = models.FloatField(null=True)
    deduplication_possible_duplicate_score = models.FloatField(null=True)
    deduplication_batch_duplicates_percentage = models.IntegerField(null=True)
    deduplication_batch_duplicates_allowed = models.IntegerField(null=True)
    deduplication_golden_record_duplicates_percentage = models.IntegerField(null=True)
    deduplication_golden_record_duplicates_allowed = models.IntegerField(null=True)
    deduplication_ignore_withdraw = models.BooleanField(null=True)
    biometric_deduplication_threshold = models.FloatField(null=True)
    is_accountability_applicable = models.BooleanField(null=True)
    active = models.BooleanField(null=True)
    enable_email_notification = models.BooleanField(null=True)
    parent = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="businessarea_parent", blank=True, null=True
    )
    office_country = models.ForeignKey(
        "Country", on_delete=models.DO_NOTHING, related_name="businessarea_office_country", blank=True, null=True
    )
    rdi_import_xlsx_disabled = models.BooleanField(null=True)
    vision_integration_active = models.BooleanField(null=True)
    timezone = models.CharField(null=True)
    ingest_source = models.CharField(null=True)

    class Meta:
        managed = False
        db_table = "core_businessarea"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class BusinessareaCountries(HopeModel):
    id = models.BigAutoField(primary_key=True)
    businessarea = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="businessareacountries_businessarea", null=True
    )
    country = models.ForeignKey(
        "Country", on_delete=models.DO_NOTHING, related_name="businessareacountries_country", null=True
    )

    class Meta:
        managed = False
        db_table = "core_businessarea_countries"

    class Tenant:
        tenant_filter_field: str = "__all__"


class BusinessareaPaymentCountries(HopeModel):
    id = models.BigAutoField(primary_key=True)
    businessarea = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="businessareapaymentcountries_businessarea", null=True
    )
    country = models.ForeignKey(
        "Country", on_delete=models.DO_NOTHING, related_name="businessareapaymentcountries_country", null=True
    )

    class Meta:
        managed = False
        db_table = "core_businessarea_payment_countries"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Countrycodemap(HopeModel):
    id = models.BigAutoField(primary_key=True)
    ca_code = models.CharField(unique=True, null=True)
    country = models.OneToOneField(
        "Country", on_delete=models.DO_NOTHING, related_name="countrycodemap_country", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "core_countrycodemap"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Currency(HopeModel):
    id = models.BigAutoField(primary_key=True)
    code = models.CharField(null=True)
    name = models.CharField(null=True)
    is_crypto = models.BooleanField(null=True)
    vision_code = models.CharField(null=True)
    active = models.BooleanField(null=True)
    number_of_decimals = models.SmallIntegerField(null=True)

    class Meta:
        managed = False
        db_table = "core_currency"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class DataCollectingType(HopeModel):
    id = models.BigAutoField(primary_key=True)
    created = models.DateTimeField(null=True)
    modified = models.DateTimeField(null=True)
    label = models.CharField(null=True)
    code = models.CharField(null=True)
    type = models.CharField(blank=True, null=True)
    description = models.TextField(null=True)
    active = models.BooleanField(null=True)
    deprecated = models.BooleanField(null=True)
    individual_filters_available = models.BooleanField(null=True)
    household_filters_available = models.BooleanField(null=True)
    recalculate_composition = models.BooleanField(null=True)
    weight = models.SmallIntegerField(null=True)
    collects_individual_data = models.BooleanField(null=True)
    payee_type = models.ForeignKey(
        "Payeetype", on_delete=models.DO_NOTHING, related_name="datacollectingtype_payee_type", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "core_datacollectingtype"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.code)


class DatacollectingtypeCompatibleTypes(HopeModel):
    id = models.BigAutoField(primary_key=True)
    from_datacollectingtype = models.ForeignKey(
        DataCollectingType,
        on_delete=models.DO_NOTHING,
        related_name="datacollectingtypecompatibletypes_from_datacollectingtype",
        null=True,
    )
    to_datacollectingtype = models.ForeignKey(
        DataCollectingType,
        on_delete=models.DO_NOTHING,
        related_name="datacollectingtypecompatibletypes_to_datacollectingtype",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "core_datacollectingtype_compatible_types"

    class Tenant:
        tenant_filter_field: str = "__all__"


class DatacollectingtypeLimitTo(HopeModel):
    id = models.BigAutoField(primary_key=True)
    datacollectingtype = models.ForeignKey(
        DataCollectingType,
        on_delete=models.DO_NOTHING,
        related_name="datacollectingtypelimitto_datacollectingtype",
        null=True,
    )
    businessarea = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="datacollectingtypelimitto_businessarea", null=True
    )

    class Meta:
        managed = False
        db_table = "core_datacollectingtype_limit_to"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Payeetype(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    name = models.CharField(unique=True, null=True)
    gl_code = models.CharField(null=True)
    description = models.TextField(null=True)
    active = models.BooleanField(null=True)
    weight = models.SmallIntegerField(null=True)
    default_data_collecting_type = models.ForeignKey(
        DataCollectingType,
        on_delete=models.DO_NOTHING,
        related_name="payeetype_default_data_collecting_type",
        blank=True,
        null=True,
    )

    class Meta:
        managed = False
        db_table = "core_payeetype"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Periodicasyncjob(HopeModel):
    id = models.BigAutoField(primary_key=True)
    version = models.BigIntegerField(null=True)
    description = models.CharField(blank=True, null=True)
    curr_async_result_id = models.CharField(blank=True, null=True)
    last_async_result_id = models.CharField(blank=True, null=True)
    datetime_created = models.DateTimeField(null=True)
    datetime_queued = models.DateTimeField(blank=True, null=True)
    repeatable = models.BooleanField(null=True)
    celery_history = models.JSONField(null=True)
    local_status = models.CharField(blank=True, null=True)
    group_key = models.CharField(blank=True, null=True)
    type = models.CharField(null=True)
    config = models.JSONField(null=True)
    action = models.CharField(blank=True, null=True)
    sentry_id = models.CharField(blank=True, null=True)
    object_id = models.CharField(blank=True, null=True)
    job_name = models.CharField(blank=True, null=True)
    errors = models.JSONField(null=True)
    program = models.ForeignKey(
        "Program", on_delete=models.DO_NOTHING, related_name="periodicasyncjob_program", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "core_periodicasyncjob"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.description)


class Periodicfielddata(HopeModel):
    id = models.BigAutoField(primary_key=True)
    subtype = models.CharField(null=True)
    number_of_rounds = models.IntegerField(null=True)
    rounds_names = models.TextField(null=True)  # This field type is a guess.

    class Meta:
        managed = False
        db_table = "core_periodicfielddata"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Area(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    original_id = models.UUIDField(blank=True, null=True)
    name = models.CharField(null=True)
    p_code = models.CharField(unique=True, blank=True, null=True)
    valid_from = models.DateTimeField(blank=True, null=True)
    valid_until = models.DateTimeField(blank=True, null=True)
    extras = models.JSONField(null=True)
    lft = models.IntegerField(null=True)
    rght = models.IntegerField(null=True)
    tree_id = models.IntegerField(null=True)
    level = models.IntegerField(null=True)
    area_type = models.ForeignKey("Areatype", on_delete=models.DO_NOTHING, related_name="area_area_type", null=True)
    parent = models.ForeignKey("self", on_delete=models.DO_NOTHING, related_name="area_parent", blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "geo_area"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Areatype(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    original_id = models.UUIDField(blank=True, null=True)
    name = models.CharField(null=True)
    area_level = models.IntegerField(null=True)
    valid_from = models.DateTimeField(blank=True, null=True)
    valid_until = models.DateTimeField(blank=True, null=True)
    extras = models.JSONField(null=True)
    lft = models.IntegerField(null=True)
    rght = models.IntegerField(null=True)
    tree_id = models.IntegerField(null=True)
    level = models.IntegerField(null=True)
    country = models.ForeignKey("Country", on_delete=models.DO_NOTHING, related_name="areatype_country", null=True)
    parent = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="areatype_parent", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "geo_areatype"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Country(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    original_id = models.UUIDField(blank=True, null=True)
    name = models.CharField(null=True)
    short_name = models.CharField(null=True)
    iso_code2 = models.CharField(unique=True, null=True)
    iso_code3 = models.CharField(unique=True, null=True)
    iso_num = models.CharField(unique=True, null=True)
    valid_from = models.DateTimeField(blank=True, null=True)
    valid_until = models.DateTimeField(blank=True, null=True)
    extras = models.JSONField(null=True)
    lft = models.IntegerField(null=True)
    rght = models.IntegerField(null=True)
    tree_id = models.IntegerField(null=True)
    level = models.IntegerField(null=True)
    parent = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="country_parent", blank=True, null=True
    )
    currency = models.ForeignKey(
        Currency, on_delete=models.DO_NOTHING, related_name="country_currency", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "geo_country"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Grievancedocument(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    name = models.CharField(blank=True, null=True)
    file = models.CharField(blank=True, null=True)
    file_size = models.IntegerField(blank=True, null=True)
    content_type = models.CharField(null=True)
    grievance_ticket = models.ForeignKey(
        "Grievanceticket",
        on_delete=models.DO_NOTHING,
        related_name="grievancedocument_grievance_ticket",
        blank=True,
        null=True,
    )

    class Meta:
        managed = False
        db_table = "grievance_grievancedocument"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Grievanceticket(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    version = models.BigIntegerField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    user_modified = models.DateTimeField(blank=True, null=True)
    status = models.IntegerField(null=True)
    category = models.IntegerField(null=True)
    issue_type = models.IntegerField(blank=True, null=True)
    description = models.TextField(null=True)
    area = models.CharField(null=True)
    language = models.TextField(null=True)
    consent = models.BooleanField(null=True)
    extras = models.JSONField(null=True)
    ignored = models.BooleanField(null=True)
    household_unicef_id = models.CharField(blank=True, null=True)
    priority = models.IntegerField(null=True)
    urgency = models.IntegerField(null=True)
    comments = models.TextField(blank=True, null=True)
    admin2 = models.ForeignKey(
        Area, on_delete=models.DO_NOTHING, related_name="grievanceticket_admin2", blank=True, null=True
    )
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="grievanceticket_business_area", null=True
    )
    copied_from = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="grievanceticket_copied_from", blank=True, null=True
    )
    registration_data_import = models.ForeignKey(
        "DataRegistrationdataimport",
        on_delete=models.DO_NOTHING,
        related_name="grievanceticket_registration_data_import",
        blank=True,
        null=True,
    )
    submission_channel = models.IntegerField(blank=True, null=True)
    assigned_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "grievance_grievanceticket"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.description)


class GrievanceticketPrograms(HopeModel):
    id = models.BigAutoField(primary_key=True)
    grievanceticket = models.ForeignKey(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="grievanceticketprograms_grievanceticket", null=True
    )
    program = models.ForeignKey(
        "Program", on_delete=models.DO_NOTHING, related_name="grievanceticketprograms_program", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_grievanceticket_programs"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Grievanceticketthrough(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    linked_ticket = models.ForeignKey(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="grievanceticketthrough_linked_ticket", null=True
    )
    main_ticket = models.ForeignKey(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="grievanceticketthrough_main_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_grievanceticketthrough"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Mytaskstracking(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    first_email_at = models.DateTimeField(blank=True, null=True)
    last_reminder_at = models.DateTimeField(blank=True, null=True)
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="mytaskstracking_business_area", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_mytaskstracking"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketaddindividualdetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    individual_data = models.JSONField(blank=True, null=True)
    approve_status = models.BooleanField(null=True)
    household = models.ForeignKey(
        "Household",
        on_delete=models.DO_NOTHING,
        related_name="ticketaddindividualdetails_household",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketaddindividualdetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketaddindividualdetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketcomplaintdetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    household = models.ForeignKey(
        "Household", on_delete=models.DO_NOTHING, related_name="ticketcomplaintdetails_household", blank=True, null=True
    )
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketcomplaintdetails_individual",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketcomplaintdetails_ticket", null=True
    )
    payment = models.ForeignKey(
        "Payment", on_delete=models.DO_NOTHING, related_name="ticketcomplaintdetails_payment", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketcomplaintdetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketdeletehouseholddetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    role_reassign_data = models.JSONField(null=True)
    approve_status = models.BooleanField(null=True)
    household = models.ForeignKey(
        "Household",
        on_delete=models.DO_NOTHING,
        related_name="ticketdeletehouseholddetails_household",
        blank=True,
        null=True,
    )
    reason_household = models.ForeignKey(
        "Household",
        on_delete=models.DO_NOTHING,
        related_name="ticketdeletehouseholddetails_reason_household",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketdeletehouseholddetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketdeletehouseholddetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketdeleteindividualdetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    role_reassign_data = models.JSONField(null=True)
    approve_status = models.BooleanField(null=True)
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketdeleteindividualdetails_individual",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketdeleteindividualdetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketdeleteindividualdetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Tickethouseholddataupdatedetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    household_data = models.JSONField(blank=True, null=True)
    household = models.ForeignKey(
        "Household", on_delete=models.DO_NOTHING, related_name="tickethouseholddataupdatedetails_household", null=True
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="tickethouseholddataupdatedetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_tickethouseholddataupdatedetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketindividualdataupdatedetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    individual_data = models.JSONField(blank=True, null=True)
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketindividualdataupdatedetails_individual",
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketindividualdataupdatedetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketindividualdataupdatedetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketneedsadjudicationdetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    is_multiple_duplicates_version = models.BooleanField(null=True)
    role_reassign_data = models.JSONField(null=True)
    extra_data = models.JSONField(null=True)
    score_min = models.FloatField(null=True)
    score_max = models.FloatField(null=True)
    is_cross_area = models.BooleanField(null=True)
    golden_records_individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketneedsadjudicationdetails_golden_records_individual",
        null=True,
    )
    possible_duplicate = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketneedsadjudicationdetails_possible_duplicate",
        blank=True,
        null=True,
    )
    selected_individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketneedsadjudicationdetails_selected_individual",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketneedsadjudicationdetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketneedsadjudicationdetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class TicketneedsadjudicationdetailsPossibleDuplicates(HopeModel):
    id = models.BigAutoField(primary_key=True)
    ticketneedsadjudicationdetails = models.ForeignKey(
        Ticketneedsadjudicationdetails,
        on_delete=models.DO_NOTHING,
        related_name="ticketneedsadjudicationdetailspossibleduplicates_ticketneedsadjudicationdetails",
        null=True,
    )
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketneedsadjudicationdetailspossibleduplicates_individual",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketneedsadjudicationdetails_possible_duplicates"

    class Tenant:
        tenant_filter_field: str = "__all__"


class TicketneedsadjudicationdetailsSelectedDistinct(HopeModel):
    id = models.BigAutoField(primary_key=True)
    ticketneedsadjudicationdetails = models.ForeignKey(
        Ticketneedsadjudicationdetails,
        on_delete=models.DO_NOTHING,
        related_name="ticketneedsadjudicationdetailsselecteddistinct_ticketneedsadjudicationdetails",
        null=True,
    )
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketneedsadjudicationdetailsselecteddistinct_individual",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketneedsadjudicationdetails_selected_distinct"

    class Tenant:
        tenant_filter_field: str = "__all__"


class TicketneedsadjudicationdetailsSelectedIndividuals(HopeModel):
    id = models.BigAutoField(primary_key=True)
    ticketneedsadjudicationdetails = models.ForeignKey(
        Ticketneedsadjudicationdetails,
        on_delete=models.DO_NOTHING,
        related_name="ticketneedsadjudicationdetailsselectedindividuals_ticketneedsadjudicationdetails",
        null=True,
    )
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketneedsadjudicationdetailsselectedindividuals_individual",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketneedsadjudicationdetails_selected_individuals"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketnegativefeedbackdetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    household = models.ForeignKey(
        "Household",
        on_delete=models.DO_NOTHING,
        related_name="ticketnegativefeedbackdetails_household",
        blank=True,
        null=True,
    )
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketnegativefeedbackdetails_individual",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketnegativefeedbackdetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketnegativefeedbackdetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketnote(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    description = models.TextField(null=True)
    ticket = models.ForeignKey(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketnote_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketnote"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.description)


class Ticketpaymentverificationdetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    payment_verification_status = models.CharField(null=True)
    new_status = models.CharField(blank=True, null=True)
    old_received_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    new_received_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    approve_status = models.BooleanField(null=True)
    payment_verification = models.ForeignKey(
        "Paymentverification",
        on_delete=models.DO_NOTHING,
        related_name="ticketpaymentverificationdetails_payment_verification",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketpaymentverificationdetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketpaymentverificationdetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class TicketpaymentverificationdetailsPaymentVerificaf7C9(HopeModel):
    id = models.BigAutoField(primary_key=True)
    ticketpaymentverificationdetails = models.ForeignKey(
        Ticketpaymentverificationdetails,
        on_delete=models.DO_NOTHING,
        related_name="ticketpaymentverificationdetailspaymentverificaf7c9_ticketpaymentverificationdetails",
        null=True,
    )
    paymentverification = models.ForeignKey(
        "Paymentverification",
        on_delete=models.DO_NOTHING,
        related_name="ticketpaymentverificationdetailspaymentverificaf7c9_paymentverification",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketpaymentverificationdetails_payment_verificaf7c9"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketpositivefeedbackdetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    household = models.ForeignKey(
        "Household",
        on_delete=models.DO_NOTHING,
        related_name="ticketpositivefeedbackdetails_household",
        blank=True,
        null=True,
    )
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketpositivefeedbackdetails_individual",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketpositivefeedbackdetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketpositivefeedbackdetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketreferraldetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    household = models.ForeignKey(
        "Household", on_delete=models.DO_NOTHING, related_name="ticketreferraldetails_household", blank=True, null=True
    )
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketreferraldetails_individual",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketreferraldetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketreferraldetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketseen(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    seen_at = models.DateTimeField(null=True)
    ticket = models.ForeignKey(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketseen_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketseen"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketsensitivedetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    household = models.ForeignKey(
        "Household", on_delete=models.DO_NOTHING, related_name="ticketsensitivedetails_household", blank=True, null=True
    )
    individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketsensitivedetails_individual",
        blank=True,
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketsensitivedetails_ticket", null=True
    )
    payment = models.ForeignKey(
        "Payment", on_delete=models.DO_NOTHING, related_name="ticketsensitivedetails_payment", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketsensitivedetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Ticketsystemflaggingdetails(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    approve_status = models.BooleanField(null=True)
    role_reassign_data = models.JSONField(null=True)
    golden_records_individual = models.ForeignKey(
        "Individual",
        on_delete=models.DO_NOTHING,
        related_name="ticketsystemflaggingdetails_golden_records_individual",
        null=True,
    )
    sanction_list_individual = models.ForeignKey(
        "ListSanctionlistindividual",
        on_delete=models.DO_NOTHING,
        related_name="ticketsystemflaggingdetails_sanction_list_individual",
        null=True,
    )
    ticket = models.OneToOneField(
        Grievanceticket, on_delete=models.DO_NOTHING, related_name="ticketsystemflaggingdetails_ticket", null=True
    )

    class Meta:
        managed = False
        db_table = "grievance_ticketsystemflaggingdetails"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Document(HopeModel):
    id = models.UUIDField(primary_key=True)
    rdi_merge_status = models.CharField(null=True)
    is_removed = models.BooleanField(null=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    last_sync_at = models.DateTimeField(blank=True, null=True)
    document_number = models.CharField(null=True)
    photo = models.ImageField(storage=get_hope_storage(), null=True)
    status = models.CharField(null=True)
    cleared = models.BooleanField(null=True)
    cleared_date = models.DateTimeField(null=True)
    issuance_date = models.DateTimeField(blank=True, null=True)
    expiry_date = models.DateTimeField(blank=True, null=True)
    copied_from = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="document_copied_from", blank=True, null=True
    )
    country = models.ForeignKey(
        Country, on_delete=models.DO_NOTHING, related_name="document_country", blank=True, null=True
    )
    individual = models.ForeignKey(
        "Individual", on_delete=models.DO_NOTHING, related_name="document_individual", null=True
    )
    program = models.ForeignKey(
        "Program", on_delete=models.DO_NOTHING, related_name="document_program", blank=True, null=True
    )
    type = models.ForeignKey("DocumentType", on_delete=models.DO_NOTHING, related_name="document_type", null=True)
    removed_date = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "household_document"

    class Tenant:
        tenant_filter_field: str = "__all__"


class DocumentType(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    label = models.CharField(null=True)
    key = models.CharField(unique=True, null=True)
    is_identity_document = models.BooleanField(null=True)
    unique_for_individual = models.BooleanField(null=True)
    valid_for_deduplication = models.BooleanField(null=True)

    class Meta:
        managed = False
        db_table = "household_documenttype"

    class Tenant:
        tenant_filter_field: str = "__all__"


class DocumentValidator(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    regex = models.CharField(null=True)
    type = models.ForeignKey(
        DocumentType, on_delete=models.DO_NOTHING, related_name="documentvalidator_type", null=True
    )

    class Meta:
        managed = False
        db_table = "household_documentvalidator"

    class Tenant:
        tenant_filter_field: str = "__all__"


class EntitlementCard(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    card_number = models.CharField(null=True)
    status = models.CharField(null=True)
    card_type = models.CharField(null=True)
    current_card_size = models.CharField(null=True)
    card_custodian = models.CharField(null=True)
    service_provider = models.CharField(null=True)
    household = models.ForeignKey(
        "Household", on_delete=models.DO_NOTHING, related_name="entitlementcard_household", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "household_entitlementcard"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Facility(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    name = models.CharField(null=True)
    admin_area = models.ForeignKey(Area, on_delete=models.DO_NOTHING, related_name="facility_admin_area", null=True)
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="facility_business_area", null=True
    )

    class Meta:
        managed = False
        db_table = "household_facility"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Household(HopeModel):
    id = models.UUIDField(primary_key=True)
    rdi_merge_status = models.CharField(null=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    is_removed = models.BooleanField(null=True)
    removed_date = models.DateTimeField(blank=True, null=True)
    last_sync_at = models.DateTimeField(blank=True, null=True)
    version = models.BigIntegerField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    withdrawn = models.BooleanField(null=True)
    withdrawn_date = models.DateTimeField(blank=True, null=True)
    consent_sign = models.ImageField(storage=get_hope_storage(), null=True)
    consent = models.BooleanField(blank=True, null=True)
    consent_sharing = models.CharField(null=True)
    residence_status = models.CharField(null=True)
    address = models.CharField(null=True)
    zip_code = models.CharField(blank=True, null=True)
    size = models.IntegerField(blank=True, null=True)
    female_age_group_0_5_count = models.IntegerField(blank=True, null=True)
    female_age_group_6_11_count = models.IntegerField(blank=True, null=True)
    female_age_group_12_17_count = models.IntegerField(blank=True, null=True)
    female_age_group_18_59_count = models.IntegerField(blank=True, null=True)
    female_age_group_60_count = models.IntegerField(blank=True, null=True)
    pregnant_count = models.IntegerField(blank=True, null=True)
    male_age_group_0_5_count = models.IntegerField(blank=True, null=True)
    male_age_group_6_11_count = models.IntegerField(blank=True, null=True)
    male_age_group_12_17_count = models.IntegerField(blank=True, null=True)
    male_age_group_18_59_count = models.IntegerField(blank=True, null=True)
    male_age_group_60_count = models.IntegerField(blank=True, null=True)
    female_age_group_0_5_disabled_count = models.IntegerField(blank=True, null=True)
    female_age_group_6_11_disabled_count = models.IntegerField(blank=True, null=True)
    female_age_group_12_17_disabled_count = models.IntegerField(blank=True, null=True)
    female_age_group_18_59_disabled_count = models.IntegerField(blank=True, null=True)
    female_age_group_60_disabled_count = models.IntegerField(blank=True, null=True)
    male_age_group_0_5_disabled_count = models.IntegerField(blank=True, null=True)
    male_age_group_6_11_disabled_count = models.IntegerField(blank=True, null=True)
    male_age_group_12_17_disabled_count = models.IntegerField(blank=True, null=True)
    male_age_group_18_59_disabled_count = models.IntegerField(blank=True, null=True)
    male_age_group_60_disabled_count = models.IntegerField(blank=True, null=True)
    children_count = models.IntegerField(blank=True, null=True)
    male_children_count = models.IntegerField(blank=True, null=True)
    female_children_count = models.IntegerField(blank=True, null=True)
    children_disabled_count = models.IntegerField(blank=True, null=True)
    male_children_disabled_count = models.IntegerField(blank=True, null=True)
    female_children_disabled_count = models.IntegerField(blank=True, null=True)
    returnee = models.BooleanField(blank=True, null=True)
    flex_fields = models.JSONField(null=True)
    first_registration_date = models.DateTimeField(null=True)
    last_registration_date = models.DateTimeField(null=True)
    fchild_hoh = models.BooleanField(blank=True, null=True)
    child_hoh = models.BooleanField(blank=True, null=True)
    start = models.DateTimeField(blank=True, null=True)
    deviceid = models.CharField(null=True)
    name_enumerator = models.CharField(null=True)
    org_enumerator = models.CharField(null=True)
    org_name_enumerator = models.CharField(null=True)
    village = models.CharField(null=True)
    registration_method = models.CharField(null=True)
    unhcr_id = models.CharField(null=True)
    internal_data = models.JSONField(null=True)
    detail_id = models.CharField(blank=True, null=True)
    program_registration_id = models.CharField(unique=True, blank=True, null=True)
    total_cash_received_usd = models.DecimalField(max_digits=64, decimal_places=2, blank=True, null=True)
    total_cash_received = models.DecimalField(max_digits=64, decimal_places=2, blank=True, null=True)
    family_id = models.CharField(blank=True, null=True)
    origin_unicef_id = models.CharField(blank=True, null=True)
    is_migration_handled = models.BooleanField(null=True)
    migrated_at = models.DateTimeField(blank=True, null=True)
    collect_type = models.CharField(null=True)
    kobo_submission_uuid = models.UUIDField(blank=True, null=True)
    kobo_submission_time = models.DateTimeField(blank=True, null=True)
    enumerator_rec_id = models.IntegerField(blank=True, null=True)
    flex_registrations_record_id = models.IntegerField(blank=True, null=True)
    admin1 = models.ForeignKey(
        Area, on_delete=models.DO_NOTHING, related_name="household_admin1", blank=True, null=True
    )
    admin2 = models.ForeignKey(
        Area, on_delete=models.DO_NOTHING, related_name="household_admin2", blank=True, null=True
    )
    admin3 = models.ForeignKey(
        Area, on_delete=models.DO_NOTHING, related_name="household_admin3", blank=True, null=True
    )
    admin4 = models.ForeignKey(
        Area, on_delete=models.DO_NOTHING, related_name="household_admin4", blank=True, null=True
    )
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="household_business_area", null=True
    )
    copied_from = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="household_copied_from", blank=True, null=True
    )
    country = models.ForeignKey(
        Country, on_delete=models.DO_NOTHING, related_name="household_country", blank=True, null=True
    )
    country_origin = models.ForeignKey(
        Country, on_delete=models.DO_NOTHING, related_name="household_country_origin", blank=True, null=True
    )
    head_of_household = models.OneToOneField(
        "Individual", on_delete=models.DO_NOTHING, related_name="household_head_of_household", blank=True, null=True
    )
    household_collection = models.ForeignKey(
        "HouseholdCollection",
        on_delete=models.DO_NOTHING,
        related_name="household_household_collection",
        blank=True,
        null=True,
    )
    program = models.ForeignKey("Program", on_delete=models.DO_NOTHING, related_name="household_program", null=True)
    registration_data_import = models.ForeignKey(
        "DataRegistrationdataimport",
        on_delete=models.DO_NOTHING,
        related_name="household_registration_data_import",
        blank=True,
        null=True,
    )
    other_sex_group_count = models.IntegerField(blank=True, null=True)
    unknown_sex_group_count = models.IntegerField(blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    identification_key = models.CharField(blank=True, null=True)
    originating_id = models.CharField(unique=True, blank=True, null=True)
    facility = models.ForeignKey(
        Facility, on_delete=models.DO_NOTHING, related_name="household_facility", blank=True, null=True
    )
    currency = models.ForeignKey(
        Currency, on_delete=models.DO_NOTHING, related_name="household_currency", blank=True, null=True
    )
    kab_female_age_group_0_5_count = models.IntegerField(blank=True, null=True)
    kab_female_age_group_6_11_count = models.IntegerField(blank=True, null=True)
    kab_female_age_group_12_17_count = models.IntegerField(blank=True, null=True)
    kab_female_age_group_18_59_count = models.IntegerField(blank=True, null=True)
    kab_female_age_group_60_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_0_5_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_6_11_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_12_17_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_18_59_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_60_count = models.IntegerField(blank=True, null=True)
    kab_female_age_group_0_5_disabled_count = models.IntegerField(blank=True, null=True)
    kab_female_age_group_6_11_disabled_count = models.IntegerField(blank=True, null=True)
    kab_female_age_group_12_17_disabled_count = models.IntegerField(blank=True, null=True)
    kab_female_age_group_18_59_disabled_count = models.IntegerField(blank=True, null=True)
    kab_female_age_group_60_disabled_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_0_5_disabled_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_6_11_disabled_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_12_17_disabled_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_18_59_disabled_count = models.IntegerField(blank=True, null=True)
    kab_male_age_group_60_disabled_count = models.IntegerField(blank=True, null=True)
    kab_size = models.IntegerField(blank=True, null=True)
    kab_pregnant_count = models.IntegerField(blank=True, null=True)
    kab_children_count = models.IntegerField(blank=True, null=True)
    kab_female_children_count = models.IntegerField(blank=True, null=True)
    kab_male_children_count = models.IntegerField(blank=True, null=True)
    kab_children_disabled_count = models.IntegerField(blank=True, null=True)
    kab_female_children_disabled_count = models.IntegerField(blank=True, null=True)
    kab_male_children_disabled_count = models.IntegerField(blank=True, null=True)
    kab_other_sex_group_count = models.IntegerField(blank=True, null=True)
    kab_unknown_sex_group_count = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "household_household"

    class Tenant:
        tenant_filter_field: str = "__all__"


class HouseholdExtraRdis(HopeModel):
    id = models.BigAutoField(primary_key=True)
    household = models.ForeignKey(
        Household, on_delete=models.DO_NOTHING, related_name="householdextrardis_household", null=True
    )
    registrationdataimport = models.ForeignKey(
        "DataRegistrationdataimport",
        on_delete=models.DO_NOTHING,
        related_name="householdextrardis_registrationdataimport",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "household_household_extra_rdis"

    class Tenant:
        tenant_filter_field: str = "__all__"


class HouseholdCollection(HopeModel):
    id = models.BigAutoField(primary_key=True)
    unicef_id = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "household_householdcollection"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Individual(HopeModel):
    id = models.UUIDField(primary_key=True)
    rdi_merge_status = models.CharField(null=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    is_removed = models.BooleanField(null=True)
    removed_date = models.DateTimeField(blank=True, null=True)
    last_sync_at = models.DateTimeField(blank=True, null=True)
    version = models.BigIntegerField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    duplicate = models.BooleanField(null=True)
    duplicate_date = models.DateTimeField(blank=True, null=True)
    withdrawn = models.BooleanField(null=True)
    withdrawn_date = models.DateTimeField(blank=True, null=True)
    individual_id = models.CharField(null=True)
    photo = models.ImageField(storage=get_hope_storage(), null=True)
    full_name = models.CharField(null=True)
    given_name = models.CharField(null=True)
    middle_name = models.CharField(null=True)
    family_name = models.CharField(null=True)
    sex = models.CharField(null=True)
    birth_date = models.DateField(null=True)
    estimated_birth_date = models.BooleanField(null=True)
    marital_status = models.CharField(null=True)
    phone_no = models.CharField(null=True)
    phone_no_valid = models.BooleanField(blank=True, null=True)
    phone_no_alternative = models.CharField(null=True)
    phone_no_alternative_valid = models.BooleanField(blank=True, null=True)
    email = models.CharField(null=True)
    payment_delivery_phone_no = models.CharField(blank=True, null=True)
    relationship = models.CharField(null=True)
    work_status = models.CharField(null=True)
    first_registration_date = models.DateField(null=True)
    last_registration_date = models.DateField(null=True)
    flex_fields = models.JSONField(null=True)
    internal_data = models.JSONField(null=True)
    enrolled_in_nutrition_programme = models.BooleanField(blank=True, null=True)
    deduplication_golden_record_status = models.CharField(null=True)
    deduplication_batch_status = models.CharField(null=True)
    deduplication_golden_record_results = models.JSONField(null=True)
    deduplication_batch_results = models.JSONField(null=True)
    imported_individual_id = models.UUIDField(blank=True, null=True)
    sanction_list_possible_match = models.BooleanField(null=True)
    sanction_list_confirmed_match = models.BooleanField(null=True)
    pregnant = models.BooleanField(blank=True, null=True)
    disability = models.CharField(null=True)
    observed_disability = models.CharField(null=True)
    disability_certificate_picture = models.ImageField(storage=get_hope_storage(), blank=True, null=True)
    seeing_disability = models.CharField(null=True)
    hearing_disability = models.CharField(null=True)
    physical_disability = models.CharField(null=True)
    memory_disability = models.CharField(null=True)
    selfcare_disability = models.CharField(null=True)
    comms_disability = models.CharField(null=True)
    who_answers_phone = models.CharField(null=True)
    who_answers_alt_phone = models.CharField(null=True)
    fchild_hoh = models.BooleanField(null=True)
    child_hoh = models.BooleanField(null=True)
    detail_id = models.CharField(blank=True, null=True)
    program_registration_id = models.CharField(blank=True, null=True)
    preferred_language = models.CharField(blank=True, null=True)
    relationship_confirmed = models.BooleanField(null=True)
    age_at_registration = models.SmallIntegerField(blank=True, null=True)
    origin_unicef_id = models.CharField(blank=True, null=True)
    is_migration_handled = models.BooleanField(null=True)
    migrated_at = models.DateTimeField(blank=True, null=True)
    vector_column = models.TextField(blank=True, null=True)  # This field type is a guess.
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="individual_business_area", null=True
    )
    copied_from = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="individual_copied_from", blank=True, null=True
    )
    household = models.ForeignKey(
        Household, on_delete=models.DO_NOTHING, related_name="individual_household", blank=True, null=True
    )
    individual_collection = models.ForeignKey(
        "Individualcollection",
        on_delete=models.DO_NOTHING,
        related_name="individual_individual_collection",
        blank=True,
        null=True,
    )
    program = models.ForeignKey("Program", on_delete=models.DO_NOTHING, related_name="individual_program", null=True)
    registration_data_import = models.ForeignKey(
        "DataRegistrationdataimport",
        on_delete=models.DO_NOTHING,
        related_name="individual_registration_data_import",
        null=True,
    )
    biometric_deduplication_batch_results = models.JSONField(null=True)
    biometric_deduplication_batch_status = models.CharField(null=True)
    biometric_deduplication_golden_record_results = models.JSONField(null=True)
    biometric_deduplication_golden_record_status = models.CharField(null=True)
    identification_key = models.CharField(blank=True, null=True)
    originating_id = models.CharField(unique=True, blank=True, null=True)
    country_workspace_id = models.CharField(blank=True, null=True)
    family_name_latin = models.CharField(blank=True, null=True)
    full_name_latin = models.CharField(blank=True, null=True)
    given_name_latin = models.CharField(blank=True, null=True)
    middle_name_latin = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "household_individual"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Individualcollection(HopeModel):
    id = models.BigAutoField(primary_key=True)
    unicef_id = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "household_individualcollection"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Individualidentity(HopeModel):
    id = models.BigAutoField(primary_key=True)
    created = models.DateTimeField(null=True)
    modified = models.DateTimeField(null=True)
    rdi_merge_status = models.CharField(null=True)
    is_removed = models.BooleanField(null=True)
    number = models.CharField(null=True)
    copied_from = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="individualidentity_copied_from", blank=True, null=True
    )
    country = models.ForeignKey(
        Country, on_delete=models.DO_NOTHING, related_name="individualidentity_country", blank=True, null=True
    )
    individual = models.ForeignKey(
        Individual, on_delete=models.DO_NOTHING, related_name="individualidentity_individual", null=True
    )
    removed_date = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "household_individualidentity"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Individualroleinhousehold(HopeModel):
    id = models.UUIDField(primary_key=True)
    rdi_merge_status = models.CharField(null=True)
    is_removed = models.BooleanField(null=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    last_sync_at = models.DateTimeField(blank=True, null=True)
    role = models.CharField(null=True)
    copied_from = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="individualroleinhousehold_copied_from", blank=True, null=True
    )
    household = models.ForeignKey(
        Household, on_delete=models.DO_NOTHING, related_name="individualroleinhousehold_household", null=True
    )
    individual = models.ForeignKey(
        Individual, on_delete=models.DO_NOTHING, related_name="individualroleinhousehold_individual", null=True
    )
    removed_date = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "household_individualroleinhousehold"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Acceptanceprocessthreshold(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    payments_range_usd = django.contrib.postgres.fields.IntegerRangeField(null=True)
    approval_number_required = models.IntegerField(null=True)
    authorization_number_required = models.IntegerField(null=True)
    finance_release_number_required = models.IntegerField(null=True)
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="acceptanceprocessthreshold_business_area", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_acceptanceprocessthreshold"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Account(HopeModel):
    id = models.UUIDField(primary_key=True)
    rdi_merge_status = models.CharField(null=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    signature_hash = models.CharField(null=True)
    data = models.JSONField(null=True)
    unique_key = models.CharField(blank=True, null=True)
    individual = models.ForeignKey(
        Individual, on_delete=models.DO_NOTHING, related_name="account_individual", null=True
    )
    is_unique = models.BooleanField(null=True)
    account_type = models.ForeignKey(
        "Accounttype", on_delete=models.DO_NOTHING, related_name="account_account_type", null=True
    )
    number = models.CharField(blank=True, null=True)
    financial_institution = models.ForeignKey(
        "Financialinstitution",
        on_delete=models.DO_NOTHING,
        related_name="account_financial_institution",
        blank=True,
        null=True,
    )
    active = models.BooleanField(null=True)

    class Meta:
        managed = False
        db_table = "payment_account"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Accountattachment(HopeModel):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(null=True)
    file = models.CharField(null=True)
    uploaded_at = models.DateTimeField(null=True)
    account = models.ForeignKey(
        Account, on_delete=models.DO_NOTHING, related_name="accountattachment_account", null=True
    )
    extra = models.BooleanField(null=True)

    class Meta:
        managed = False
        db_table = "payment_accountattachment"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Accounttype(HopeModel):
    id = models.BigAutoField(primary_key=True)
    key = models.CharField(unique=True, null=True)
    label = models.CharField(null=True)
    unique_fields = models.TextField(null=True)  # This field type is a guess.
    payment_gateway_id = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "payment_accounttype"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Approval(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    type = models.CharField(null=True)
    comment = models.CharField(blank=True, null=True)
    approval_process = models.ForeignKey(
        "Approvalprocess", on_delete=models.DO_NOTHING, related_name="approval_approval_process", null=True
    )
    created_by_name = models.CharField(null=True)
    created_by_job_title = models.CharField(null=True)
    created_by_job_title_source = models.CharField(null=True)

    class Meta:
        managed = False
        db_table = "payment_approval"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Approvalprocess(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    sent_for_approval_date = models.DateTimeField(blank=True, null=True)
    sent_for_authorization_date = models.DateTimeField(blank=True, null=True)
    sent_for_finance_release_date = models.DateTimeField(blank=True, null=True)
    approval_number_required = models.IntegerField(null=True)
    authorization_number_required = models.IntegerField(null=True)
    finance_release_number_required = models.IntegerField(null=True)
    payment_plan = models.ForeignKey(
        "PaymentPlan", on_delete=models.DO_NOTHING, related_name="approvalprocess_payment_plan", null=True
    )
    sent_for_approval_by_name = models.CharField(null=True)
    sent_for_approval_by_job_title = models.CharField(null=True)
    sent_for_approval_by_job_title_source = models.CharField(null=True)
    sent_for_authorization_by_name = models.CharField(null=True)
    sent_for_authorization_by_job_title = models.CharField(null=True)
    sent_for_authorization_by_job_title_source = models.CharField(null=True)
    sent_for_finance_release_by_name = models.CharField(null=True)
    sent_for_finance_release_by_job_title = models.CharField(null=True)
    sent_for_finance_release_by_job_title_source = models.CharField(null=True)

    class Meta:
        managed = False
        db_table = "payment_approvalprocess"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Deliverymechanism(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    payment_gateway_id = models.CharField(unique=True, blank=True, null=True)
    code = models.CharField(unique=True, null=True)
    name = models.CharField(unique=True, null=True)
    is_active = models.BooleanField(null=True)
    transfer_type = models.CharField(null=True)
    account_type = models.ForeignKey(
        Accounttype, on_delete=models.DO_NOTHING, related_name="deliverymechanism_account_type", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "payment_deliverymechanism"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Deliverymechanismconfig(HopeModel):
    id = models.BigAutoField(primary_key=True)
    required_fields = models.TextField(null=True)  # This field type is a guess.
    country = models.ForeignKey(
        Country, on_delete=models.DO_NOTHING, related_name="deliverymechanismconfig_country", blank=True, null=True
    )
    delivery_mechanism = models.ForeignKey(
        Deliverymechanism,
        on_delete=models.DO_NOTHING,
        related_name="deliverymechanismconfig_delivery_mechanism",
        null=True,
    )
    fsp = models.ForeignKey(
        "Financialserviceprovider", on_delete=models.DO_NOTHING, related_name="deliverymechanismconfig_fsp", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_deliverymechanismconfig"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Financialinstitution(HopeModel):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    name = models.CharField(null=True)
    type = models.CharField(null=True)
    country = models.ForeignKey(
        Country, on_delete=models.DO_NOTHING, related_name="financialinstitution_country", blank=True, null=True
    )
    swift_code = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "payment_financialinstitution"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Financialinstitutionmapping(HopeModel):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    code = models.CharField(null=True)
    financial_institution = models.ForeignKey(
        Financialinstitution,
        on_delete=models.DO_NOTHING,
        related_name="financialinstitutionmapping_financial_institution",
        null=True,
    )
    financial_service_provider = models.ForeignKey(
        "Financialserviceprovider",
        on_delete=models.DO_NOTHING,
        related_name="financialinstitutionmapping_financial_service_provider",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "payment_financialinstitutionmapping"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.code)


class Financialserviceprovider(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    name = models.CharField(unique=True, null=True)
    vision_vendor_number = models.CharField(unique=True, null=True)
    distribution_limit = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    communication_channel = models.CharField(null=True)
    data_transfer_configuration = models.JSONField(blank=True, null=True)
    payment_gateway_id = models.CharField(blank=True, null=True)
    internal_data = models.JSONField(null=True)

    class Meta:
        managed = False
        db_table = "payment_financialserviceprovider"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class FinancialserviceproviderAllowedBusinessAreas(HopeModel):
    id = models.BigAutoField(primary_key=True)
    financialserviceprovider = models.ForeignKey(
        Financialserviceprovider,
        on_delete=models.DO_NOTHING,
        related_name="financialserviceproviderallowedbusinessareas_financialserviceprovider",
        null=True,
    )
    businessarea = models.ForeignKey(
        BusinessArea,
        on_delete=models.DO_NOTHING,
        related_name="financialserviceproviderallowedbusinessareas_businessarea",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "payment_financialserviceprovider_allowed_business_areas"

    class Tenant:
        tenant_filter_field: str = "__all__"


class FinancialserviceproviderDeliveryMechanisms(HopeModel):
    id = models.BigAutoField(primary_key=True)
    financialserviceprovider = models.ForeignKey(
        Financialserviceprovider,
        on_delete=models.DO_NOTHING,
        related_name="financialserviceproviderdeliverymechanisms_financialserviceprovider",
        null=True,
    )
    deliverymechanism = models.ForeignKey(
        Deliverymechanism,
        on_delete=models.DO_NOTHING,
        related_name="financialserviceproviderdeliverymechanisms_deliverymechanism",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "payment_financialserviceprovider_delivery_mechanisms"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Financialserviceproviderxlsxtemplate(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    name = models.CharField(null=True)
    columns = models.CharField(null=True)
    core_fields = models.TextField(null=True)  # This field type is a guess.
    flex_fields = models.TextField(null=True)  # This field type is a guess.
    document_types = models.TextField(null=True)  # This field type is a guess.

    class Meta:
        managed = False
        db_table = "payment_financialserviceproviderxlsxtemplate"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Followupinstruction(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    background_action_status = models.CharField(blank=True, null=True)
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="followupinstruction_business_area", null=True
    )
    program = models.ForeignKey(
        "Program", on_delete=models.DO_NOTHING, related_name="followupinstruction_program", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_followupinstruction"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Fspnamemapping(HopeModel):
    id = models.BigAutoField(primary_key=True)
    external_name = models.CharField(null=True)
    hope_name = models.CharField(null=True)
    source = models.CharField(null=True)
    fsp = models.ForeignKey(
        Financialserviceprovider, on_delete=models.DO_NOTHING, related_name="fspnamemapping_fsp", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_fspnamemapping"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Fspxlsxtemplateperdeliverymechanism(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    delivery_mechanism = models.ForeignKey(
        Deliverymechanism,
        on_delete=models.DO_NOTHING,
        related_name="fspxlsxtemplateperdeliverymechanism_delivery_mechanism",
        blank=True,
        null=True,
    )
    financial_service_provider = models.ForeignKey(
        Financialserviceprovider,
        on_delete=models.DO_NOTHING,
        related_name="fspxlsxtemplateperdeliverymechanism_financial_service_provider",
        null=True,
    )
    xlsx_template = models.ForeignKey(
        Financialserviceproviderxlsxtemplate,
        on_delete=models.DO_NOTHING,
        related_name="fspxlsxtemplateperdeliverymechanism_xlsx_template",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "payment_fspxlsxtemplateperdeliverymechanism"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Payment(HopeModel):
    is_removed = models.BooleanField(null=True)
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    signature_hash = models.CharField(null=True)
    status = models.CharField(null=True)
    status_date = models.DateTimeField(null=True)
    entitlement_quantity = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    entitlement_quantity_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    delivered_quantity = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    delivered_quantity_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    delivery_date = models.DateTimeField(blank=True, null=True)
    transaction_reference_id = models.CharField(blank=True, null=True)
    transaction_status_blockchain_link = models.CharField(blank=True, null=True)
    conflicted = models.BooleanField(null=True)
    excluded = models.BooleanField(null=True)
    entitlement_date = models.DateTimeField(blank=True, null=True)
    is_follow_up = models.BooleanField(null=True)
    reason_for_unsuccessful_payment = models.CharField(blank=True, null=True)
    order_number = models.IntegerField(blank=True, null=True)
    token_number = models.IntegerField(blank=True, null=True)
    additional_collector_name = models.CharField(blank=True, null=True)
    additional_document_type = models.CharField(blank=True, null=True)
    additional_document_number = models.CharField(blank=True, null=True)
    fsp_auth_code = models.CharField(blank=True, null=True)
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="payment_business_area", null=True
    )
    collector = models.ForeignKey(Individual, on_delete=models.DO_NOTHING, related_name="payment_collector", null=True)
    delivery_type = models.ForeignKey(
        Deliverymechanism, on_delete=models.DO_NOTHING, related_name="payment_delivery_type", blank=True, null=True
    )
    financial_service_provider = models.ForeignKey(
        Financialserviceprovider,
        on_delete=models.DO_NOTHING,
        related_name="payment_financial_service_provider",
        blank=True,
        null=True,
    )
    head_of_household = models.ForeignKey(
        Individual, on_delete=models.DO_NOTHING, related_name="payment_head_of_household", blank=True, null=True
    )
    household = models.ForeignKey(Household, on_delete=models.DO_NOTHING, related_name="payment_household", null=True)
    parent = models.ForeignKey("PaymentPlan", on_delete=models.DO_NOTHING, related_name="payment_parent", null=True)
    program = models.ForeignKey("Program", on_delete=models.DO_NOTHING, related_name="payment_program", null=True)
    source_payment = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="payment_source_payment", blank=True, null=True
    )
    is_cash_assist = models.BooleanField(null=True)
    internal_data = models.JSONField(null=True)
    vulnerability_score = models.DecimalField(max_digits=6, decimal_places=3, blank=True, null=True)
    has_valid_wallet = models.BooleanField(null=True)
    parent_split = models.ForeignKey(
        "Paymentplansplit", on_delete=models.DO_NOTHING, related_name="payment_parent_split", blank=True, null=True
    )
    extras = models.JSONField(null=True)
    sent_to_fsp_date = models.DateTimeField(blank=True, null=True)
    collector_type = models.CharField(null=True)
    currency = models.ForeignKey(
        Currency, on_delete=models.DO_NOTHING, related_name="payment_currency", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "payment_payment"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Paymenthouseholdsnapshot(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    snapshot_data = models.JSONField(null=True)
    household_id = models.UUIDField(null=True)
    payment = models.OneToOneField(
        Payment, on_delete=models.DO_NOTHING, related_name="paymenthouseholdsnapshot_payment", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_paymenthouseholdsnapshot"

    class Tenant:
        tenant_filter_field: str = "__all__"


class PaymentPlan(HopeModel):
    is_removed = models.BooleanField(null=True)
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    version = models.BigIntegerField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    status_date = models.DateTimeField(null=True)
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    exchange_rate = models.DecimalField(max_digits=15, decimal_places=8, blank=True, null=True)
    total_entitled_quantity = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_entitled_quantity_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_entitled_quantity_revised = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_entitled_quantity_revised_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_delivered_quantity = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_delivered_quantity_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_undelivered_quantity = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_undelivered_quantity_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    status = models.CharField(null=True)
    background_action_status = models.CharField(blank=True, null=True)
    dispersion_start_date = models.DateField(blank=True, null=True)
    dispersion_end_date = models.DateField(blank=True, null=True)
    female_children_count = models.IntegerField(null=True)
    male_children_count = models.IntegerField(null=True)
    female_adults_count = models.IntegerField(null=True)
    male_adults_count = models.IntegerField(null=True)
    total_households_count = models.IntegerField(null=True)
    total_individuals_count = models.IntegerField(null=True)
    imported_file_date = models.DateTimeField(blank=True, null=True)
    steficon_applied_date = models.DateTimeField(blank=True, null=True)
    exclusion_reason = models.TextField(blank=True, null=True)
    exclude_household_error = models.TextField(blank=True, null=True)
    name = models.CharField(blank=True, null=True)
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="paymentplan_business_area", null=True
    )
    program_cycle = models.ForeignKey(
        "ProgramCycle", on_delete=models.DO_NOTHING, related_name="paymentplan_program_cycle", null=True
    )
    source_payment_plan = models.ForeignKey(
        "self", on_delete=models.DO_NOTHING, related_name="paymentplan_source_payment_plan", blank=True, null=True
    )
    internal_data = models.JSONField(null=True)
    is_cash_assist = models.BooleanField(null=True)
    build_status = models.CharField(blank=True, null=True)
    built_at = models.DateTimeField(blank=True, null=True)
    excluded_ids = models.TextField(blank=True, null=True)
    steficon_targeting_applied_date = models.DateTimeField(blank=True, null=True)
    vulnerability_score_max = models.DecimalField(max_digits=6, decimal_places=3, blank=True, null=True)
    vulnerability_score_min = models.DecimalField(max_digits=6, decimal_places=3, blank=True, null=True)
    delivery_mechanism = models.ForeignKey(
        Deliverymechanism,
        on_delete=models.DO_NOTHING,
        related_name="paymentplan_delivery_mechanism",
        blank=True,
        null=True,
    )
    financial_service_provider = models.ForeignKey(
        Financialserviceprovider,
        on_delete=models.DO_NOTHING,
        related_name="paymentplan_financial_service_provider",
        blank=True,
        null=True,
    )
    flag_exclude_if_active_adjudication_ticket = models.BooleanField(null=True)
    flag_exclude_if_on_sanction_list = models.BooleanField(null=True)
    abort_comment = models.CharField(null=True)
    flat_amount_value = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    custom_exchange_rate = models.BooleanField(null=True)
    currency = models.ForeignKey(
        Currency, on_delete=models.DO_NOTHING, related_name="paymentplan_currency", blank=True, null=True
    )
    use_payment_gateway = models.BooleanField(null=True)
    closure_comment = models.TextField(blank=True, null=True)
    payment_plan_group = models.ForeignKey(
        "Paymentplangroup",
        on_delete=models.DO_NOTHING,
        related_name="paymentplan_payment_plan_group",
        blank=True,
        null=True,
    )
    plan_type = models.CharField(null=True)
    export_tag = models.SmallIntegerField(blank=True, null=True)
    follow_up_instruction = models.ForeignKey(
        Followupinstruction,
        on_delete=models.DO_NOTHING,
        related_name="paymentplan_follow_up_instruction",
        blank=True,
        null=True,
    )
    closed_by_name = models.CharField(null=True)
    closed_by_job_title = models.CharField(null=True)
    closed_by_job_title_source = models.CharField(null=True)

    class Meta:
        managed = False
        db_table = "payment_paymentplan"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class PaymentplanPaymentPlanPurposes(HopeModel):
    id = models.BigAutoField(primary_key=True)
    paymentplan = models.ForeignKey(
        PaymentPlan, on_delete=models.DO_NOTHING, related_name="paymentplanpaymentplanpurposes_paymentplan", null=True
    )
    paymentplanpurpose = models.ForeignKey(
        "Paymentplanpurpose",
        on_delete=models.DO_NOTHING,
        related_name="paymentplanpaymentplanpurposes_paymentplanpurpose",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "payment_paymentplan_payment_plan_purposes"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Paymentplangroup(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    name = models.CharField(null=True)
    cycle = models.ForeignKey(
        "ProgramCycle", on_delete=models.DO_NOTHING, related_name="paymentplangroup_cycle", null=True
    )
    background_action_status = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "payment_paymentplangroup"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Paymentplanpurpose(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    name = models.CharField(unique=True, null=True)
    description = models.TextField(null=True)

    class Meta:
        managed = False
        db_table = "payment_paymentplanpurpose"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class PaymentplanpurposeLimitTo(HopeModel):
    id = models.BigAutoField(primary_key=True)
    paymentplanpurpose = models.ForeignKey(
        Paymentplanpurpose,
        on_delete=models.DO_NOTHING,
        related_name="paymentplanpurposelimitto_paymentplanpurpose",
        null=True,
    )
    businessarea = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="paymentplanpurposelimitto_businessarea", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_paymentplanpurpose_limit_to"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Paymentplansplit(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    split_type = models.CharField(null=True)
    chunks_no = models.IntegerField(blank=True, null=True)
    sent_to_payment_gateway = models.BooleanField(null=True)
    order = models.IntegerField(null=True)
    payment_plan = models.ForeignKey(
        PaymentPlan, on_delete=models.DO_NOTHING, related_name="paymentplansplit_payment_plan", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_paymentplansplit"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Paymentplansplitpayments(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    payment = models.ForeignKey(
        Payment, on_delete=models.DO_NOTHING, related_name="paymentplansplitpayments_payment", null=True
    )
    payment_plan_split = models.ForeignKey(
        Paymentplansplit,
        on_delete=models.DO_NOTHING,
        related_name="paymentplansplitpayments_payment_plan_split",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "payment_paymentplansplitpayments"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Paymentplansupportingdocument(HopeModel):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(null=True)
    file = models.CharField(null=True)
    uploaded_at = models.DateTimeField(null=True)
    payment_plan = models.ForeignKey(
        PaymentPlan, on_delete=models.DO_NOTHING, related_name="paymentplansupportingdocument_payment_plan", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_paymentplansupportingdocument"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Paymentverification(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    version = models.BigIntegerField(null=True)
    status = models.CharField(null=True)
    status_date = models.DateTimeField(blank=True, null=True)
    received_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    sent_to_rapid_pro = models.BooleanField(null=True)
    payment_verification_plan = models.ForeignKey(
        "Paymentverificationplan",
        on_delete=models.DO_NOTHING,
        related_name="paymentverification_payment_verification_plan",
        null=True,
    )
    payment = models.ForeignKey(
        Payment, on_delete=models.DO_NOTHING, related_name="paymentverification_payment", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_paymentverification"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Paymentverificationplan(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    version = models.BigIntegerField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    status = models.CharField(null=True)
    sampling = models.CharField(null=True)
    verification_channel = models.CharField(null=True)
    sample_size = models.IntegerField(blank=True, null=True)
    responded_count = models.IntegerField(blank=True, null=True)
    received_count = models.IntegerField(blank=True, null=True)
    not_received_count = models.IntegerField(blank=True, null=True)
    received_with_problems_count = models.IntegerField(blank=True, null=True)
    confidence_interval = models.FloatField(blank=True, null=True)
    margin_of_error = models.FloatField(blank=True, null=True)
    rapid_pro_flow_id = models.CharField(null=True)
    rapid_pro_flow_start_uuids = models.TextField(null=True)  # This field type is a guess.
    age_filter = models.JSONField(blank=True, null=True)
    excluded_admin_areas_filter = models.JSONField(blank=True, null=True)
    sex_filter = models.CharField(blank=True, null=True)
    activation_date = models.DateTimeField(blank=True, null=True)
    completion_date = models.DateTimeField(blank=True, null=True)
    xlsx_file_exporting = models.BooleanField(null=True)
    xlsx_file_imported = models.BooleanField(null=True)
    error = models.CharField(blank=True, null=True)
    payment_plan = models.ForeignKey(
        PaymentPlan, on_delete=models.DO_NOTHING, related_name="paymentverificationplan_payment_plan", null=True
    )

    class Meta:
        managed = False
        db_table = "payment_paymentverificationplan"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Paymentverificationsummary(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    status = models.CharField(null=True)
    activation_date = models.DateTimeField(blank=True, null=True)
    completion_date = models.DateTimeField(blank=True, null=True)
    payment_plan = models.OneToOneField(
        PaymentPlan,
        on_delete=models.DO_NOTHING,
        related_name="paymentverificationsummary_payment_plan",
        blank=True,
        null=True,
    )

    class Meta:
        managed = False
        db_table = "payment_paymentverificationsummary"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Westernuniondata(HopeModel):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(unique=True, null=True)
    date = models.DateField(blank=True, null=True)
    amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    status = models.CharField(null=True)
    error_msg = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "payment_westernuniondata"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Westernunioninvoice(HopeModel):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(unique=True, null=True)
    is_legacy = models.BooleanField(null=True)
    advice_name = models.CharField(blank=True, null=True)
    charges = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    error_msg = models.TextField(blank=True, null=True)
    net_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    matched_data = models.ForeignKey(
        Westernuniondata,
        on_delete=models.DO_NOTHING,
        related_name="westernunioninvoice_matched_data",
        blank=True,
        null=True,
    )
    status = models.CharField(null=True)

    class Meta:
        managed = False
        db_table = "payment_westernunioninvoice"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class Westernunioninvoicepayment(HopeModel):
    id = models.BigAutoField(primary_key=True)
    transaction_status = models.CharField(blank=True, null=True)
    payment = models.ForeignKey(
        Payment, on_delete=models.DO_NOTHING, related_name="westernunioninvoicepayment_payment", null=True
    )
    western_union_invoice = models.ForeignKey(
        Westernunioninvoice,
        on_delete=models.DO_NOTHING,
        related_name="westernunioninvoicepayment_western_union_invoice",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "payment_westernunioninvoicepayment"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Westernunionpaymentplanreport(HopeModel):
    id = models.BigAutoField(primary_key=True)
    sent = models.BooleanField(null=True)
    payment_plan = models.ForeignKey(
        PaymentPlan, on_delete=models.DO_NOTHING, related_name="westernunionpaymentplanreport_payment_plan", null=True
    )
    invoice = models.ForeignKey(
        Westernunioninvoice,
        on_delete=models.DO_NOTHING,
        related_name="westernunionpaymentplanreport_invoice",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "payment_westernunionpaymentplanreport"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Beneficiarygroup(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    name = models.CharField(unique=True, null=True)
    group_label = models.CharField(null=True)
    group_label_plural = models.CharField(null=True)
    member_label = models.CharField(null=True)
    member_label_plural = models.CharField(null=True)
    payee_type = models.ForeignKey(
        Payeetype, on_delete=models.DO_NOTHING, related_name="beneficiarygroup_payee_type", blank=True, null=True
    )
    active = models.BooleanField(null=True)

    class Meta:
        managed = False
        db_table = "program_beneficiarygroup"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class BeneficiarygroupDataCollectingTypes(HopeModel):
    id = models.BigAutoField(primary_key=True)
    beneficiarygroup = models.ForeignKey(
        Beneficiarygroup,
        on_delete=models.DO_NOTHING,
        related_name="beneficiarygroupdatacollectingtypes_beneficiarygroup",
        null=True,
    )
    datacollectingtype = models.ForeignKey(
        DataCollectingType,
        on_delete=models.DO_NOTHING,
        related_name="beneficiarygroupdatacollectingtypes_datacollectingtype",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "program_beneficiarygroup_data_collecting_types"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Program(HopeModel):
    is_removed = models.BooleanField(null=True)
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    last_sync_at = models.DateTimeField(blank=True, null=True)
    version = models.BigIntegerField(null=True)
    name = models.CharField(null=True)
    status = models.CharField(null=True)
    start_date = models.DateField(null=True)
    end_date = models.DateField(blank=True, null=True)
    description = models.CharField(null=True)
    budget = models.DecimalField(max_digits=11, decimal_places=2, null=True)
    frequency_of_payments = models.CharField(null=True)
    sector = models.CharField(null=True)
    scope = models.CharField(blank=True, null=True)
    cash_plus = models.BooleanField(null=True)
    population_goal = models.IntegerField(null=True)
    administrative_areas_of_implementation = models.CharField(null=True)
    is_visible = models.BooleanField(null=True)
    household_count = models.IntegerField(null=True)
    individual_count = models.IntegerField(null=True)
    partner_access = models.CharField(null=True)
    biometric_deduplication_enabled = models.BooleanField(null=True)
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="program_business_area", null=True
    )
    data_collecting_type = models.ForeignKey(
        DataCollectingType, on_delete=models.DO_NOTHING, related_name="program_data_collecting_type", null=True
    )
    beneficiary_group = models.ForeignKey(
        Beneficiarygroup, on_delete=models.DO_NOTHING, related_name="program_beneficiary_group", null=True
    )
    collision_detector = models.CharField(null=True)
    code = models.CharField(null=True)
    reconciliation_window_in_days = models.IntegerField(null=True)
    send_reconciliation_window_expiry_notifications = models.BooleanField(null=True)
    identification_key_individual_label = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "program_program"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class ProgramAdminAreas(HopeModel):
    id = models.BigAutoField(primary_key=True)
    program = models.ForeignKey(
        Program, on_delete=models.DO_NOTHING, related_name="programadminareas_program", null=True
    )
    area = models.ForeignKey(Area, on_delete=models.DO_NOTHING, related_name="programadminareas_area", null=True)

    class Meta:
        managed = False
        db_table = "program_program_admin_areas"

    class Tenant:
        tenant_filter_field: str = "__all__"


class ProgramPaymentPlanPurposes(HopeModel):
    id = models.BigAutoField(primary_key=True)
    program = models.ForeignKey(
        Program, on_delete=models.DO_NOTHING, related_name="programpaymentplanpurposes_program", null=True
    )
    paymentplanpurpose = models.ForeignKey(
        Paymentplanpurpose,
        on_delete=models.DO_NOTHING,
        related_name="programpaymentplanpurposes_paymentplanpurpose",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "program_program_payment_plan_purposes"

    class Tenant:
        tenant_filter_field: str = "__all__"


class ProgramSanctionLists(HopeModel):
    id = models.BigAutoField(primary_key=True)
    program = models.ForeignKey(
        Program, on_delete=models.DO_NOTHING, related_name="programsanctionlists_program", null=True
    )
    sanctionlist = models.ForeignKey(
        "ListSanctionlist", on_delete=models.DO_NOTHING, related_name="programsanctionlists_sanctionlist", null=True
    )

    class Meta:
        managed = False
        db_table = "program_program_sanction_lists"

    class Tenant:
        tenant_filter_field: str = "__all__"


class ProgramCycle(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    version = models.BigIntegerField(null=True)
    unicef_id = models.CharField(blank=True, null=True)
    title = models.CharField(blank=True, null=True)
    status = models.CharField(null=True)
    start_date = models.DateField(null=True)
    end_date = models.DateField(blank=True, null=True)
    program = models.ForeignKey(Program, on_delete=models.DO_NOTHING, related_name="programcycle_program", null=True)

    class Meta:
        managed = False
        db_table = "program_programcycle"

    class Tenant:
        tenant_filter_field: str = "__all__"


class DataBiometricdedupesimilaritypair(HopeModel):
    id = models.BigAutoField(primary_key=True)
    similarity_score = models.DecimalField(max_digits=5, decimal_places=2, null=True)
    individual1 = models.ForeignKey(
        Individual,
        on_delete=models.DO_NOTHING,
        related_name="databiometricdedupesimilaritypair_individual1",
        blank=True,
        null=True,
    )
    individual2 = models.ForeignKey(
        Individual,
        on_delete=models.DO_NOTHING,
        related_name="databiometricdedupesimilaritypair_individual2",
        blank=True,
        null=True,
    )
    program = models.ForeignKey(
        Program, on_delete=models.DO_NOTHING, related_name="databiometricdedupesimilaritypair_program", null=True
    )
    status_code = models.CharField(null=True)

    class Meta:
        managed = False
        db_table = "registration_data_biometricdedupesimilaritypair"

    class Tenant:
        tenant_filter_field: str = "__all__"


class DataImportdata(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    status = models.CharField(null=True)
    business_area_slug = models.CharField(null=True)
    file = models.CharField(blank=True, null=True)
    data_type = models.CharField(null=True)
    number_of_households = models.IntegerField(blank=True, null=True)
    number_of_individuals = models.IntegerField(blank=True, null=True)
    error = models.TextField(null=True)
    validation_errors = models.TextField(null=True)
    delivery_mechanisms_validation_errors = models.TextField(null=True)
    created_by_id = models.UUIDField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "registration_data_importdata"

    class Tenant:
        tenant_filter_field: str = "__all__"


class DataKoboimportdata(HopeModel):
    importdata_ptr = models.OneToOneField(
        DataImportdata, on_delete=models.DO_NOTHING, related_name="datakoboimportdata_importdata_ptr", null=True
    )
    kobo_asset_id = models.CharField(null=True)
    only_active_submissions = models.BooleanField(null=True)
    pull_pictures = models.BooleanField(null=True)

    class Meta:
        managed = False
        db_table = "registration_data_koboimportdata"

    class Tenant:
        tenant_filter_field: str = "__all__"


class DataKoboimportedsubmission(HopeModel):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(blank=True, null=True)
    kobo_submission_uuid = models.UUIDField(null=True)
    kobo_asset_id = models.CharField(null=True)
    kobo_submission_time = models.DateTimeField(null=True)
    amended = models.BooleanField(null=True)
    imported_household = models.ForeignKey(
        Household,
        on_delete=models.DO_NOTHING,
        related_name="datakoboimportedsubmission_imported_household",
        blank=True,
        null=True,
    )
    registration_data_import = models.ForeignKey(
        "DataRegistrationdataimport",
        on_delete=models.DO_NOTHING,
        related_name="datakoboimportedsubmission_registration_data_import",
        blank=True,
        null=True,
    )

    class Meta:
        managed = False
        db_table = "registration_data_koboimportedsubmission"

    class Tenant:
        tenant_filter_field: str = "__all__"


class DataRegistrationdataimport(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    version = models.BigIntegerField(null=True)
    name = models.CharField(unique=True, null=True)
    status = models.CharField(null=True)
    import_date = models.DateTimeField(null=True)
    data_source = models.CharField(null=True)
    number_of_individuals = models.IntegerField(null=True)
    number_of_households = models.IntegerField(null=True)
    batch_duplicates = models.IntegerField(null=True)
    batch_possible_duplicates = models.IntegerField(null=True)
    batch_unique = models.IntegerField(null=True)
    golden_record_duplicates = models.IntegerField(null=True)
    golden_record_possible_duplicates = models.IntegerField(null=True)
    golden_record_unique = models.IntegerField(null=True)
    dedup_engine_batch_duplicates = models.IntegerField(null=True)
    dedup_engine_golden_record_duplicates = models.IntegerField(null=True)
    error_message = models.TextField(null=True)
    sentry_id = models.CharField(blank=True, null=True)
    pull_pictures = models.BooleanField(null=True)
    screen_beneficiary = models.BooleanField(null=True)
    excluded = models.BooleanField(null=True)
    erased = models.BooleanField(null=True)
    refuse_reason = models.CharField(blank=True, null=True)
    business_area = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="dataregistrationdataimport_business_area", null=True
    )
    import_data = models.OneToOneField(
        DataImportdata,
        on_delete=models.DO_NOTHING,
        related_name="dataregistrationdataimport_import_data",
        blank=True,
        null=True,
    )
    program = models.ForeignKey(
        Program, on_delete=models.DO_NOTHING, related_name="dataregistrationdataimport_program", null=True
    )
    import_from_ids = models.TextField(blank=True, null=True)
    exclude_external_collectors = models.BooleanField(null=True)
    country_workspace_id = models.CharField(unique=True, blank=True, null=True)

    class Meta:
        managed = False
        db_table = "registration_data_registrationdataimport"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class ListSanctionlist(HopeModel):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    name = models.CharField(null=True)
    config = models.JSONField(null=True)
    strategy = models.CharField(unique=True, null=True)

    class Meta:
        managed = False
        db_table = "sanction_list_sanctionlist"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class ListSanctionlistindividual(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    data_id = models.IntegerField(null=True)
    version_num = models.IntegerField(null=True)
    first_name = models.CharField(null=True)
    second_name = models.CharField(null=True)
    third_name = models.CharField(null=True)
    fourth_name = models.CharField(null=True)
    full_name = models.CharField(null=True)
    name_original_script = models.CharField(null=True)
    un_list_type = models.CharField(null=True)
    reference_number = models.CharField(null=True)
    listed_on = models.DateTimeField(blank=True, null=True)
    comments = models.TextField(null=True)
    designation = models.TextField(null=True)
    list_type = models.CharField(null=True)
    street = models.CharField(null=True)
    city = models.CharField(null=True)
    state_province = models.CharField(null=True)
    address_note = models.CharField(null=True)
    active = models.BooleanField(null=True)
    country_of_birth = models.ForeignKey(
        Country,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividual_country_of_birth",
        blank=True,
        null=True,
    )
    sanction_list = models.ForeignKey(
        ListSanctionlist,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividual_sanction_list",
        null=True,
    )
    internal_data = models.JSONField(null=True)

    class Meta:
        managed = False
        db_table = "sanction_list_sanctionlistindividual"

    class Tenant:
        tenant_filter_field: str = "__all__"


class ListSanctionlistindividualaliasname(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    name = models.CharField(null=True)
    individual = models.ForeignKey(
        ListSanctionlistindividual,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividualaliasname_individual",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "sanction_list_sanctionlistindividualaliasname"

    class Tenant:
        tenant_filter_field: str = "__all__"

    def __str__(self) -> str:
        return str(self.name)


class ListSanctionlistindividualcountries(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    country = models.ForeignKey(
        Country,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividualcountries_country",
        blank=True,
        null=True,
    )
    individual = models.ForeignKey(
        ListSanctionlistindividual,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividualcountries_individual",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "sanction_list_sanctionlistindividualcountries"

    class Tenant:
        tenant_filter_field: str = "__all__"


class ListSanctionlistindividualdateofbirth(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    date = models.DateField(null=True)
    individual = models.ForeignKey(
        ListSanctionlistindividual,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividualdateofbirth_individual",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "sanction_list_sanctionlistindividualdateofbirth"

    class Tenant:
        tenant_filter_field: str = "__all__"


class ListSanctionlistindividualdocument(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    document_number = models.CharField(null=True)
    type_of_document = models.CharField(null=True)
    date_of_issue = models.CharField(blank=True, null=True)
    note = models.CharField(null=True)
    individual = models.ForeignKey(
        ListSanctionlistindividual,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividualdocument_individual",
        null=True,
    )
    issuing_country = models.ForeignKey(
        Country,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividualdocument_issuing_country",
        blank=True,
        null=True,
    )

    class Meta:
        managed = False
        db_table = "sanction_list_sanctionlistindividualdocument"

    class Tenant:
        tenant_filter_field: str = "__all__"


class ListSanctionlistindividualnationalities(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    individual = models.ForeignKey(
        ListSanctionlistindividual,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividualnationalities_individual",
        null=True,
    )
    nationality = models.ForeignKey(
        Country,
        on_delete=models.DO_NOTHING,
        related_name="listsanctionlistindividualnationalities_nationality",
        blank=True,
        null=True,
    )

    class Meta:
        managed = False
        db_table = "sanction_list_sanctionlistindividualnationalities"

    class Tenant:
        tenant_filter_field: str = "__all__"


class ListUploadedxlsxfile(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    file = models.CharField(null=True)
    associated_email = models.CharField(null=True)

    class Meta:
        managed = False
        db_table = "sanction_list_uploadedxlsxfile"

    class Tenant:
        tenant_filter_field: str = "__all__"


class ListUploadedxlsxfileSelectedLists(HopeModel):
    id = models.BigAutoField(primary_key=True)
    uploadedxlsxfile = models.ForeignKey(
        ListUploadedxlsxfile,
        on_delete=models.DO_NOTHING,
        related_name="listuploadedxlsxfileselectedlists_uploadedxlsxfile",
        null=True,
    )
    sanctionlist = models.ForeignKey(
        ListSanctionlist,
        on_delete=models.DO_NOTHING,
        related_name="listuploadedxlsxfileselectedlists_sanctionlist",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "sanction_list_uploadedxlsxfile_selected_lists"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Targetingcriteriarule(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    household_ids = models.TextField(null=True)
    individual_ids = models.TextField(null=True)
    payment_plan = models.ForeignKey(
        PaymentPlan, on_delete=models.DO_NOTHING, related_name="targetingcriteriarule_payment_plan", null=True
    )
    alternative_collectors_ids = models.TextField(null=True)

    class Meta:
        managed = False
        db_table = "targeting_targetingcriteriarule"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Targetingcriteriarulefilter(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    comparison_method = models.CharField(null=True)
    flex_field_classification = models.CharField(null=True)
    field_name = models.CharField(null=True)
    arguments = models.JSONField(null=True)
    round_number = models.IntegerField(blank=True, null=True)
    targeting_criteria_rule = models.ForeignKey(
        Targetingcriteriarule,
        on_delete=models.DO_NOTHING,
        related_name="targetingcriteriarulefilter_targeting_criteria_rule",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "targeting_targetingcriteriarulefilter"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Targetingindividualblockrulefilter(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    comparison_method = models.CharField(null=True)
    flex_field_classification = models.CharField(null=True)
    field_name = models.CharField(null=True)
    arguments = models.JSONField(null=True)
    round_number = models.IntegerField(blank=True, null=True)
    individuals_filters_block = models.ForeignKey(
        "Targetingindividualrulefilterblock",
        on_delete=models.DO_NOTHING,
        related_name="targetingindividualblockrulefilter_individuals_filters_block",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "targeting_targetingindividualblockrulefilter"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Targetingindividualrulefilterblock(HopeModel):
    id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)
    target_only_hoh = models.BooleanField(null=True)
    targeting_criteria_rule = models.ForeignKey(
        Targetingcriteriarule,
        on_delete=models.DO_NOTHING,
        related_name="targetingindividualrulefilterblock_targeting_criteria_rule",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "targeting_targetingindividualrulefilterblock"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Downpayment(HopeModel):
    rec_serial_number = models.IntegerField(primary_key=True)
    business_area = models.CharField(null=True)
    down_payment_reference = models.CharField(null=True)
    document_type = models.CharField(null=True)
    consumed_fc_number = models.CharField(null=True)
    consumed_fc_item_number = models.CharField(blank=True, null=True)
    total_down_payment_amount_local = models.DecimalField(max_digits=15, decimal_places=2, null=True)
    total_down_payment_amount_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    currency_code = models.CharField(blank=True, null=True)
    posting_date = models.DateField(blank=True, null=True)
    doc_year = models.IntegerField(blank=True, null=True)
    doc_number = models.CharField(blank=True, null=True)
    doc_item_number = models.CharField(blank=True, null=True)
    create_date = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(blank=True, null=True)
    update_date = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(blank=True, null=True)
    office = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="downpayment_office", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "vision_downpayment"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Fundscommitment(HopeModel):
    rec_serial_number = models.IntegerField(primary_key=True)
    business_area = models.CharField(blank=True, null=True)
    funds_commitment_number = models.CharField(blank=True, null=True)
    document_type = models.CharField(blank=True, null=True)
    document_text = models.CharField(blank=True, null=True)
    currency_code = models.CharField(blank=True, null=True)
    gl_account = models.CharField(blank=True, null=True)
    commitment_amount_local = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    commitment_amount_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_open_amount_local = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_open_amount_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    vendor_id = models.CharField(blank=True, null=True)
    posting_date = models.DateField(blank=True, null=True)
    vision_approval = models.CharField(blank=True, null=True)
    document_reference = models.CharField(blank=True, null=True)
    fc_status = models.CharField(blank=True, null=True)
    funds_commitment_item = models.CharField(blank=True, null=True)
    wbs_element = models.CharField(blank=True, null=True)
    grant_number = models.CharField(blank=True, null=True)
    create_date = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(blank=True, null=True)
    update_date = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(blank=True, null=True)
    sponsor = models.CharField(blank=True, null=True)
    sponsor_name = models.CharField(blank=True, null=True)
    fund = models.CharField(blank=True, null=True)
    funds_center = models.CharField(blank=True, null=True)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    office = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="fundscommitment_office", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "vision_fundscommitment"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Fundscommitmentheader(HopeModel):
    id = models.BigAutoField(primary_key=True)
    funds_commitment_number = models.CharField(unique=True, null=True)
    vendor_id = models.CharField(blank=True, null=True)
    posting_date = models.DateField(blank=True, null=True)
    document_reference = models.CharField(blank=True, null=True)
    fc_status = models.CharField(blank=True, null=True)
    currency = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "vision_fundscommitmentheader"

    class Tenant:
        tenant_filter_field: str = "__all__"


class FundscommitmentheaderPaymentPlans(HopeModel):
    id = models.BigAutoField(primary_key=True)
    fundscommitmentheader = models.ForeignKey(
        Fundscommitmentheader,
        on_delete=models.DO_NOTHING,
        related_name="fundscommitmentheaderpaymentplans_fundscommitmentheader",
        null=True,
    )
    paymentplan = models.ForeignKey(
        PaymentPlan,
        on_delete=models.DO_NOTHING,
        related_name="fundscommitmentheaderpaymentplans_paymentplan",
        null=True,
    )

    class Meta:
        managed = False
        db_table = "vision_fundscommitmentheader_payment_plans"

    class Tenant:
        tenant_filter_field: str = "__all__"


class Fundscommitmentitem(HopeModel):
    funds_commitment_item = models.CharField(null=True)
    rec_serial_number = models.IntegerField(primary_key=True)
    vendor_id = models.CharField(blank=True, null=True)
    business_area = models.CharField(blank=True, null=True)
    posting_date = models.DateField(blank=True, null=True)
    vision_approval = models.CharField(blank=True, null=True)
    document_reference = models.CharField(blank=True, null=True)
    fc_status = models.CharField(blank=True, null=True)
    wbs_element = models.CharField(blank=True, null=True)
    grant_number = models.CharField(blank=True, null=True)
    document_type = models.CharField(blank=True, null=True)
    document_text = models.CharField(blank=True, null=True)
    currency_code = models.CharField(blank=True, null=True)
    gl_account = models.CharField(blank=True, null=True)
    commitment_amount_local = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    commitment_amount_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_open_amount_local = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_open_amount_usd = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    sponsor = models.CharField(blank=True, null=True)
    sponsor_name = models.CharField(blank=True, null=True)
    fund = models.CharField(blank=True, null=True)
    funds_center = models.CharField(blank=True, null=True)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    create_date = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(blank=True, null=True)
    update_date = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(blank=True, null=True)
    funds_commitment_header = models.ForeignKey(
        Fundscommitmentheader,
        on_delete=models.DO_NOTHING,
        related_name="fundscommitmentitem_funds_commitment_header",
        null=True,
    )
    office = models.ForeignKey(
        BusinessArea, on_delete=models.DO_NOTHING, related_name="fundscommitmentitem_office", blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "vision_fundscommitmentitem"

    class Tenant:
        tenant_filter_field: str = "__all__"
