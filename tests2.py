from django.test import TestCase

class PagesTests(TestCase):

    def test_page_sante_repond(self):
        reponse = self.client.get("/sante/")
        self.assertEqual(reponse.status_code, 200)

    def test_page_accueil_repond(self):
        reponse = self.client.get("/")
        self.assertEqual(reponse.status_code, 200)