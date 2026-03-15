from django.db import models

class Client(models.Model):

    num_compte = models.AutoField(primary_key=True)

    nom_client = models.CharField(max_length=100)

    solde = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    def __str__(self):
        return self.nom_client