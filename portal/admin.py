from django.contrib import admin
from portal.models import Software
from import_export.admin import ImportExportModelAdmin

# Register your models here.

admin.site.site_header = "Tecnológico Nacional de México"
admin.site.index_title = "Tecnologías Python"
admin.site.site_title = "TecNM"

class SoftwareAdmin(ImportExportModelAdmin):
    list_display=('id','nivel','nombre','define')

admin.site.register(Software, SoftwareAdmin)