from django.db import models


class AuditVersement(models.Model):

    TYPE_ACTION = [

        ('INSERT', 'Insertion'),
        ('UPDATE', 'Modification'),
        ('DELETE', 'Suppression'),

    ]

    type_action = models.CharField(
        max_length=10,
        choices=TYPE_ACTION
    )

    date_operation = models.DateTimeField()

    num_versement = models.IntegerField()

    num_compte = models.IntegerField()

    nom_client = models.CharField(max_length=100)

    montant_ancien = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True
    )

    montant_nouv = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True
    )

    utilisateur = models.CharField(max_length=100)