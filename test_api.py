import unittest
from api import app,validate,load
from unittest.mock import patch

class Contracts(unittest.TestCase):
    def setUp(self):
        self.client=app.test_client()

    def test_index(self):
        self.assertEqual(self.client.get('/').status_code,200)

    def test_invalid(self):
        for path in ['/api/v1/dados?x=1','/api/v1/partidas?ano=','/api/v1/partidas?ano=a','/api/v1/partidas?ano=2020&ano=2020','/api/v1/partidas?mando=','/api/v1/partidas?mando=outro','/api/v1/partidas?campo=1']:
            self.assertEqual(self.client.get(path).status_code,400)

    def test_unavailable(self):
        for exc in [FileNotFoundError(),ValueError()]:
            with patch('api.load',side_effect=exc):
                for route in ['/api/v1/dados','/api/v1/partidas']:
                    res=self.client.get(route)
                    self.assertEqual(res.status_code,503)
                    self.assertIn('erro',res.json)

    def test_http(self):
        self.assertEqual(self.client.post('/api/v1/dados').status_code,405)
        self.assertEqual(self.client.get('/inexistente').status_code,404)

    def test_local(self):
        try:
            data=load()
        except FileNotFoundError:
            self.assertEqual(self.client.get('/api/v1/dados').status_code,503)
            return
        self.assertEqual(self.client.get('/api/v1/dados').json,data)
        self.assertEqual(self.client.get('/api/v1/partidas').json,data['j'])
        for side in ['Mandante','Visitante']:
            self.assertEqual(self.client.get('/api/v1/partidas?mando='+side).json,[r for r in data['j'] if r['mando']==side])
