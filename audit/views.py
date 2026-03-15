from django.shortcuts import render
from .models import AuditVersement
from django.db.models import Count


def audit_view(request):

    audits = AuditVersement.objects.all()

    stats = AuditVersement.objects.values(
        "type_action"
    ).annotate(total=Count("type_action"))

    context = {

        "audits": audits,

        "stats": stats

    }

    return render(request, "audit.html", context)