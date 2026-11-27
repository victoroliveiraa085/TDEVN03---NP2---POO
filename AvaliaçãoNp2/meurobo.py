
import unittest
from unittest.mock import MagicMock

# Cria um Bot falso antes de importar o teumano
class FakeBot:
    def __init__(self):
        self.forward = MagicMock()
        self.back = MagicMock()
        self.turn_right = MagicMock()
        self.turn_left = MagicMock()
        self.fire = MagicMock()
        self.is_running = MagicMock()

fake_module = MagicMock()
fake_module.Bot = FakeBot
sys.modules["robocode_tank_royale"] = MagicMock()
sys.modules["robocode_tank_royale.bot_api"] = fake_module

from teumano import Teumano  # noqa: E402


class TestTeumano(unittest.TestCase):
    def setUp(self):
        self.bot = Teumano()

    def test_on_scanned_bot_atira_com_potencia_1(self):
        self.bot.on_scanned_bot(event=None)
        self.bot.fire.assert_called_once_with(1)

    def test_on_hit_by_bullet_gira_e_anda(self):
        self.bot.on_hit_by_bullet(event=None)
        self.bot.turn_right.assert_called_once_with(10)
        self.bot.forward.assert_called_once_with(100)

    def test_on_hit_wall_recua_e_gira(self):
        self.bot.on_hit_wall(event=None)
        self.bot.back.assert_called_once_with(50)
        self.bot.turn_right.assert_called_once_with(90)

    def test_run_executa_um_ciclo_completo(self):
        # is_running retorna True uma vez e depois False
        self.bot.is_running.side_effect = [True, False]
        self.bot.run()
        self.assertEqual(self.bot.forward.call_count, 3)
        self.assertEqual(self.bot.fire.call_count, 3)
        self.bot.fire.assert_called_with(1.5)

    def test_run_nao_faz_nada_se_nao_esta_rodando(self):
        self.bot.is_running.return_value = False
        self.bot.run()
        self.bot.forward.assert_not_called()
        self.bot.fire.assert_not_called()


if __name__ == "__main__":
    unittest.main()