  
from robocode_tanko_ryale.bot_api import bot # type: ignore

class teumano(bot):
    def __init__(self):
        super().__init__()
    def run(self):
        while True:
           self.move(100) #move 100 undades para frente 
           self.turn_right(10) #move 10 graus para direita 
           self.fire (1,5) #atira 1,5 vezes
           self.turn_left(10) #gira 10 graus para a esquerda
           self .move(100) #move 100 undades para frente 
           self.turn_right(10) #gira 10 graus para a direita
           self.fire(1,5) #atira 1,5 vezes
           self.turn_left(10) #gira 10 graus para a esquerda
           self.move(100) #move 100 undades para frente 
           self.turn_right(10) #gira 10 graus para a direita
           self.fire(1,5) #atira 1,5 vezes
            #self.set_turn_rate() #define a velocidade
            #self.set_forward() #programa o deslocamento do tanque para frente
            #self.set_fire() #programa um disparo com potencia

    def on_scanned_bot(self,event): #funcao que é chamada quando o robo detecta outro robo
        self.fire(1) #atira 1 vez

    def on_hit_by_bullet(self,event):#Funcao quee é chamada quando o robo é atingido por uma bala
        self.set_turn_rate(10) #
        self.set_forward(100)

    def on_hit_walk(self,event):
        self.set_turn_rate(10) 
        self.set_forward(100)

if __name__ == "__main__":
    bot = teumano()
    bot.start()