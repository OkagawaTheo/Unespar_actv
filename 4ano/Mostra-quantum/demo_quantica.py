import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Button
from braket.circuits import Circuit
from braket.devices import LocalSimulator

class MostraBraket:
    def __init__(self):
        self.etapa = 0
        self.device = LocalSimulator()
        
        self.fig, self.ax = plt.subplots(figsize=(12, 6))
        plt.subplots_adjust(bottom=0.25) 
        
        ax_reiniciar = plt.axes([0.15, 0.05, 0.2, 0.075])
        ax_voltar    = plt.axes([0.40, 0.05, 0.2, 0.075])
        ax_proximo   = plt.axes([0.65, 0.05, 0.2, 0.075])
        
        self.btn_reiniciar = Button(ax_reiniciar, 'Reiniciar')
        self.btn_voltar = Button(ax_voltar, 'Voltar Etapa')
        self.btn_proximo = Button(ax_proximo, 'Próximo Passo')
        
        self.btn_reiniciar.on_clicked(self.reiniciar)
        self.btn_voltar.on_clicked(self.voltar)
        self.btn_proximo.on_clicked(self.proximo_passo)
        
        self.atualizar_grafico()
        plt.show()

    def processar_circuito(self):
        cor_neutra = ['#b0b0b0'] * 8
        cor_alvo = ['#e63946'] * 8      
        cor_alvo[5] = '#ff9900'         # A senha correta (101)
        
        vazio = [0.0] * 8

        if self.etapa == 0:
            amplitudes = list(vazio); amplitudes[0] = 1.0
            return amplitudes, '1. Clássico: Testa a senha "000"... Incorreta.', cor_neutra, None
            
        elif self.etapa == 1:
            amplitudes = list(vazio); amplitudes[1] = 1.0
            return amplitudes, '2. Clássico: Testa a senha "001"... Incorreta.', cor_neutra, None
            
        elif self.etapa == 2:
            amplitudes = list(vazio); amplitudes[2] = 1.0
            return amplitudes, '3. Clássico: Testa a senha "010"... Incorreta.', cor_neutra, None
            
        elif self.etapa == 3:
            return vazio, '4. Clássico: Testa uma por uma. Muito lento! Vamos ligar o Quântico...', cor_neutra, None

        elif self.etapa == 4:
            circ = Circuit().h(0).h(1).h(2).state_vector()
            sv = self.device.run(circ, shots=0).result().values[0]
            return np.real(sv), '5.  Testa todas as 8 senhas de uma só vez!', cor_alvo, None
            
        elif self.etapa == 5:
            circ = Circuit().h(0).h(1).h(2)
            circ.x(1).h(2).ccnot(0, 1, 2).h(2).x(1) 
            sv = self.device.run(circ.state_vector(), shots=0).result().values[0]
            return np.real(sv), '6. Encontra a senha "101" e inverte a onda dela para baixo!', cor_alvo, None
            
        elif self.etapa == 6:
            circ = Circuit().h(0).h(1).h(2)
            circ.x(1).h(2).ccnot(0, 1, 2).h(2).x(1)
            sv = self.device.run(circ.state_vector(), shots=0).result().values[0]
            return np.real(sv), '7. Efeito: A onda invertida ', cor_alvo, 0.265
            
        elif self.etapa == 7:
            circ = Circuit().h(0).h(1).h(2)
            circ.x(1).h(2).ccnot(0, 1, 2).h(2).x(1)
            sv = self.device.run(circ.state_vector(), shots=0).result().values[0]
            return np.real(sv), '8. A distância de cada onda até a linha verde será rebatida para cima', cor_alvo, 0.265

        elif self.etapa == 8:
            circ = Circuit().h(0).h(1).h(2)
            circ.x(1).h(2).ccnot(0, 1, 2).h(2).x(1)
            circ.h(0).h(1).h(2)
            circ.x(0).x(1).x(2)
            circ.h(2).ccnot(0, 1, 2).h(2)
            circ.x(0).x(1).x(2)
            circ.h(0).h(1).h(2)
            
            # Inverte novamente as colunas
            sv = -np.real(self.device.run(circ.state_vector(), shots=0).result().values[0])
            return sv, '9. Amplificação: As erradas perdem força e a certa é jogada lá pro alto!', cor_alvo, 0.265
            
        return vazio, 'Fim', cor_neutra, None

    def atualizar_grafico(self):
        self.ax.clear()
        
        amplitudes, titulo, cores, linha_media = self.processar_circuito()
        estados = ['000', '001', '010', '011', '100', '101', '110', '111']
        
        self.ax.bar(estados, amplitudes, color=cores, edgecolor='black', linewidth=1)
        
        self.ax.set_ylim(-1.1, 1.1)
        self.ax.axhline(0, color='black', linewidth=1.5) 
        
        if linha_media is not None:
            self.ax.axhline(linha_media, color='#2a9d8f', linestyle='--', linewidth=2.5, label='Média das Ondas')
            self.ax.legend(loc='upper right')
        
        self.ax.set_ylabel('Amplitude da Onda')
        self.ax.set_title(titulo, pad=20, fontsize=12, fontweight='bold')
        self.fig.canvas.draw_idle()

    def proximo_passo(self, event):
        if self.etapa < 8: 
            self.etapa += 1
            self.atualizar_grafico()

    def voltar(self, event):
        if self.etapa > 0: 
            self.etapa -= 1
            self.atualizar_grafico()

    def reiniciar(self, event):
        self.etapa = 0
        self.atualizar_grafico()

if __name__ == '__main__':
    demo = ApresentacaoSenha()