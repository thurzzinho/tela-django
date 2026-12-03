from django.contrib import admin

from .models import SintomaOpcao
from .models import MensagemTriagem

admin.site.register(SintomaOpcao)
admin.site.register(MensagemTriagem)