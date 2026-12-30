from django.test import TestCase
from django.urls import reverse


class PageAccueilTests(TestCase):
    def test_la_page_presente_les_cinq_services(self):
        reponse = self.client.get(reverse("accueil:page_accueil"))
        self.assertEqual(reponse.status_code, 200)
        for service in ("web", "db", "redis", "nginx", "traefik"):
            self.assertContains(reponse, f'id="{service}"')
