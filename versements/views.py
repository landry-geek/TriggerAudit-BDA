from django.shortcuts import render, redirect
from .models import Versement
from clients.models import Client
from django.db import IntegrityError, connection
from django.contrib import messages

def liste_versements(request):
    query = """
        SELECT v.num_versement, v.num_cheque, v.client_id, c.nom_client, v.montant,
               SUM(v2.montant) AS solde_apres
        FROM versements_versement v
        JOIN clients_client c ON v.client_id = c.num_compte
        JOIN versements_versement v2
          ON v2.client_id = v.client_id AND v2.num_versement <= v.num_versement
        GROUP BY v.num_versement, v.num_cheque, v.client_id, c.nom_client, v.montant
        ORDER BY v.client_id, v.num_versement
    """

    with connection.cursor() as cursor:
        cursor.execute(query)
        versements = dictfetchall(cursor)

    clients = Client.objects.all()
    context = {
        "versements": versements,
        "clients": clients
    }
    return render(request, "versements.html", context)


# utilitaire pour récupérer les résultats en dictionnaire
def dictfetchall(cursor):
    "Retourne toutes les lignes d'un curseur sous forme de dict"
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]

def add_versement(request):

    if request.method == "POST":

        num_cheque = request.POST["num_cheque"]
        client_id = request.POST["client"]
        montant = request.POST["montant"]

        try:

            Versement.objects.create(
                num_cheque=num_cheque,
                client_id=client_id,
                montant=montant
            )

            messages.success(request, "Versement ajouté.")

        except IntegrityError:

            messages.error(
                request,
                "Ce numéro de chèque est déjà utilisé pour ce client."
            )

    return redirect("liste_versements")

def delete_versement(request, id):

    versement = Versement.objects.get(
        num_versement=id
    )

    versement.delete()

    return redirect("liste_versements")

def update_versement(request, id):

    versement = Versement.objects.get(num_versement=id)

    clients = Client.objects.all()

    if request.method == "POST":

        versement.num_cheque = request.POST["num_cheque"]

        versement.client_id = request.POST["client"]

        versement.montant = request.POST["montant"]

        versement.save()

        return redirect("liste_versements")

    context = {
        "v": versement,
        "clients": clients
    }

    return render(request, "update_versement.html", context)