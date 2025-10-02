from django.contrib import admin

# Register your models here.
from .models import Petition, Vote
class PetitionAdmin(admin.ModelAdmin):
    ordering = ['name']
    search_fields = ['name']
admin.site.register(Petition, PetitionAdmin)
admin.site.register(Vote)