import tkinter as tk


root = tk.Tk()


class TelaInicial():
    def __init__(self):
        self.tela_principal()
        root.mainloop()

    def tela_principal(self):
        self.tela = root
        self.tela.title("Quiz do Vestibulando")
        self.tela.geometry("1080x720")               #Tamanho inicial da tela   Horizontal X Vertical; X vs Y
        self.tela.resizable(True, True)              #Responsividade.           Horizontal X Vertical; X vs Y   
        self.tela.minsize(width=720, height=540)

        self.frame = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.frame.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.text = tk.Label(self.frame, text = "Quiz do Vestibular", background = "#a3e3aa" , font = 2000)
        self.text.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.iniciar = tk.Button(self.frame, text = "Iniciar", bd = 2, background = "#32e644", command = self.p1)
        self.iniciar.place(relx = 0.4, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        
    def tela_inicial2(self):
        self.frame = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.frame.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.text = tk.Label(self.frame, text = "Quiz do Vestibular", background = "#a3e3aa" , font = 2000)
        self.text.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.iniciar = tk.Button(self.frame, text = "Iniciar", bd = 2, background = "#32e644", command = self.p1)
        self.iniciar.place(relx = 0.4, rely = 0.4, relheight = 0.07, relwidth = 0.16)

    def tela_final(self):
        self.frame = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.frame.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.text = tk.Label(self.frame, text = "Você Terminou o quiz! Arrase no vestibular!", background = "#a3e3aa" , font = 2000)
        self.text.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.iniciar = tk.Button(self.frame, text = "Ir para o início", bd = 2, background = "#32e644", command = self.tela_inicial2)
        self.iniciar.place(relx = 0.4, rely = 0.4, relheight = 0.07, relwidth = 0.16)

    def tela_erro(self):
        self.frameerro = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.frameerro.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelerro = tk.Label(self.frameerro, text = "Você errou!", background = "#a3e3aa" , font = 2000)
        self.labelerro.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot_erro = tk.Button(self.frameerro, text= "Reiniciar", bd = 2, background = "#32e644", command = self.tela_inicial2)
        self.bot_erro.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)







    def p1(self):
        self.frame.destroy()
        self.framep1 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep1.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp1 = tk.Label(self.framep1, text = "Quem foi o primeiro presidente do Brasil?", background = "#a3e3aa" , font = 2000)
        self.labelp1.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p1 = tk.Button(self.framep1, text= "Deodoro da Fonseca", bd = 2, background = "#32e644", command = self.p2)
        self.bot2p1 = tk.Button(self.framep1, text= "Castelo Branco", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p1 = tk.Button(self.framep1, text= "Getúlio Vargas", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p1 = tk.Button(self.framep1, text= "Dom João VI", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p1.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p1.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p1.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p1.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p2(self):
        self.framep1.destroy()
        self.framep2 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep2.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp2 = tk.Label(self.framep2, text = "Qual é a fórmula da velocidade escalar?", background = "#a3e3aa" , font = 2000)
        self.labelp2.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p2 = tk.Button(self.framep2, text= "Fórmula 1", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p2 = tk.Button(self.framep2, text= "P = F/A", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p2 = tk.Button(self.framep2, text= "s = d/Δt", bd = 2, background = "#32e644", command = self.p3)
        self.bot4p2 = tk.Button(self.framep2, text= "a = v/Δt", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p2.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p2.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p2.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p2.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p3(self):
        self.framep2.destroy()
        self.framep3 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep3.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp3 = tk.Label(self.framep3, text = "O quadrado da soma", background = "#a3e3aa" , font = 2000)
        self.labelp3.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p3 = tk.Button(self.framep3, text= "É a soma dos quadrados", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p3 = tk.Button(self.framep3, text= "É um triângulo retângulo", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p3 = tk.Button(self.framep3, text= "a^2 + 2ab + b^2", bd = 2, background = "#32e644", command = self.p4)
        self.bot4p3 = tk.Button(self.framep3, text= "É a hipotenusa dos catetos^3", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p3.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p3.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p3.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p3.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p4(self):
        self.framep3.destroy()
        self.framep4 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep4.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp4 = tk.Label(self.framep4, text = "Qual é o composto químico que absorve luz violeta, vermelha e azul e reflete luz verde nas plantas?", background = "#a3e3aa" , font = 2000)
        self.labelp4.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p4 = tk.Button(self.framep4, text= "CO2", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p4 = tk.Button(self.framep4, text= "Seiva", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p4 = tk.Button(self.framep4, text= "Estômato", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p4 = tk.Button(self.framep4, text= "Clorofila", bd = 2, background = "#32e644", command = self.p5)

        self.bot1p4.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p4.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p4.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p4.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        
    def p5(self):
        self.framep4.destroy()
        self.framep5 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep5.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp5 = tk.Label(self.framep5, text = "Soma dos Ângulos internos de um triangulo", background = "#a3e3aa" , font = 2000)
        self.labelp5.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p5 = tk.Button(self.framep5, text= "360°", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p5 = tk.Button(self.framep5, text= "180°", bd = 2, background = "#32e644", command = self.p6)
        self.bot3p5 = tk.Button(self.framep5, text= "90°", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p5 = tk.Button(self.framep5, text= "270°", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p5.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p5.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p5.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p5.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)
    
    def p6(self):
        self.framep5.destroy()
        self.framep6 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep6.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp6 = tk.Label(self.framep6, text = "Uso correto do 'cujo'", background = "#a3e3aa" , font = 2000)
        self.labelp6.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p6 = tk.Button(self.framep6, text= "Indicar posse", bd = 2, background = "#32e644", command = self.p7)
        self.bot2p6 = tk.Button(self.framep6, text= "Indicar lugar", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p6 = tk.Button(self.framep6, text= "É uma preposição", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p6 = tk.Button(self.framep6, text= "Pode-se usar no lugar do 'que'", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p6.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p6.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p6.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p6.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p7(self):
        self.framep6.destroy()
        self.framep7 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep7.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp7 = tk.Label(self.framep7, text = "Qual função não assume Imagem ≤ 0", background = "#a3e3aa" , font = 2000)
        self.labelp7.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p7 = tk.Button(self.framep7, text= "Função Modular", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p7 = tk.Button(self.framep7, text= "Função Exponencial", bd = 2, background = "#32e644", command = self.p8)
        self.bot3p7 = tk.Button(self.framep7, text= "Função Tangente", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p7 = tk.Button(self.framep7, text= "Função Quadrática", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p7.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p7.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p7.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p7.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p8(self):
        self.framep7.destroy()
        self.framep8 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep8.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp8 = tk.Label(self.framep8, text = "O cálculo de distância Real (DR) se dá por: (Cartográfia)", background = "#a3e3aa" , font = 2000)
        self.labelp8.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p8 = tk.Button(self.framep8, text= "DR = escala * dist. Mapa", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p8 = tk.Button(self.framep8, text= "DR = dist. mapa / Escala", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p8 = tk.Button(self.framep8, text= "DR = Escala / dist. Mapa", bd = 2, background = "#32e644", command = self.p9)
        self.bot4p8 = tk.Button(self.framep8, text= "DR = O quadrado da escala", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p8.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p8.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p8.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p8.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p9(self):
        self.framep8.destroy()
        self.framep9 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep9.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp9 = tk.Label(self.framep9, text = "Qual radiação é mais prejudicial ao humano?", background = "#a3e3aa" , font = 2000)
        self.labelp9.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p9 = tk.Button(self.framep9, text= "Radiação β (Beta)", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p9 = tk.Button(self.framep9, text= "Radiação α (Alfa) ", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p9 = tk.Button(self.framep9, text= "Radiação γ (Gama)", bd = 2, background = "#32e644", command = self.p10)
        self.bot4p9 = tk.Button(self.framep9, text= "Raio-X", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p9.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p9.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p9.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p9.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p10(self):
        self.framep9.destroy()
        self.framep10 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep10.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp10 = tk.Label(self.framep10, text = "Qual filosofia defende o uso da razão a qualquer custo", background = "#a3e3aa" , font = 2000)
        self.labelp10.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p10 = tk.Button(self.framep10, text= "Ceticismo", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p10 = tk.Button(self.framep10, text= "Epicurismo", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p10 = tk.Button(self.framep10, text= "Cinismo", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p10 = tk.Button(self.framep10, text= "Estoicismo", bd = 2, background = "#32e644", command = self.p11)

        self.bot1p10.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p10.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p10.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p10.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p11(self):
        self.framep10.destroy()
        self.framep11 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep11.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp11 = tk.Label(self.framep11, text = "10! / 6! = ?", background = "#a3e3aa" , font = 2000)
        self.labelp11.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p11 = tk.Button(self.framep11, text= "5040 (7!)", bd = 2, background = "#32e644", command = self.p12)
        self.bot2p11 = tk.Button(self.framep11, text= "2062,9 (6,5!)", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p11 = tk.Button(self.framep11, text= "4!", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p11 = tk.Button(self.framep11, text= "8!", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p11.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p11.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p11.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p11.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p12(self):
        self.framep11.destroy()
        self.framep12 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep12.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp12 = tk.Label(self.framep12, text = "'Igualdade, Liberdade, Fraternidade'", background = "#a3e3aa" , font = 2000)
        self.labelp12.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p12 = tk.Button(self.framep12, text= "Comunismo", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p12 = tk.Button(self.framep12, text= "Estado Novo", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p12 = tk.Button(self.framep12, text= "Revolução Russa", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p12 = tk.Button(self.framep12, text= "Revolução Francesa", bd = 2, background = "#32e644", command = self.p13)

        self.bot1p12.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p12.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p12.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p12.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p13(self):
        self.framep11.destroy()
        self.framep12 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep12.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp12 = tk.Label(self.framep12, text = "A diferença dos quadrados", background = "#a3e3aa" , font = 2000)
        self.labelp12.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p12 = tk.Button(self.framep12, text= "(a + b)(a - b)", bd = 2, background = "#32e644", command = self.p14)
        self.bot2p12 = tk.Button(self.framep12, text= "Triângulo de Pascal", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p12 = tk.Button(self.framep12, text= "a^2 - 2ab - b^2", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p12 = tk.Button(self.framep12, text= "a^2 - b^2 + C", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p12.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p12.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p12.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p12.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p14(self):
        self.framep11.destroy()
        self.framep12 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep12.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp12 = tk.Label(self.framep12, text = "A potência (P) é dada por", background = "#a3e3aa" , font = 2000)
        self.labelp12.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p12 = tk.Button(self.framep12, text= "S = So + V + T", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p12 = tk.Button(self.framep12, text= "P = corrente * tensão", bd = 2, background = "#32e644", command = self.p15)
        self.bot3p12 = tk.Button(self.framep12, text= "Kgfm^2", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p12 = tk.Button(self.framep12, text= "Q = m * c * T", bd = 2, background = "#32e644", command = self.tela_erro)

        self.bot1p12.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p12.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p12.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p12.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def p15(self):                   ### Ao adicionar mais perguntas, mude o commando do botão e fique atento ao comando dos botões no copia-cola ###
        self.framep11.destroy()
        self.framep12 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep12.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp12 = tk.Label(self.framep12, text = "O sal de cozinha é um exemplo de ", background = "#a3e3aa" , font = 2000)
        self.labelp12.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p12 = tk.Button(self.framep12, text= "Condutor elétrico", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot2p12 = tk.Button(self.framep12, text= "Vitamina", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot3p12 = tk.Button(self.framep12, text= "Ligação Covalente", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p12 = tk.Button(self.framep12, text= "Ligação Iônica", bd = 2, background = "#32e644", command = self.pfinal)

        self.bot1p12.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p12.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p12.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p12.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def pfinal(self):
        self.framep11.destroy()
        self.framep12 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep12.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp12 = tk.Label(self.framep12, text = "i² / i", background = "#a3e3aa" , font = 2000)
        self.labelp12.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p12 = tk.Button(self.framep12, text= "Vozes da sua cabeça", bd = 2, background = "#32e644", command = self.pfinalzoeira3)
        self.bot2p12 = tk.Button(self.framep12, text= "Complexo demais", bd = 2, background = "#32e644", command = self.pfinalzoeira2)
        self.bot3p12 = tk.Button(self.framep12, text= "-1", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p12 = tk.Button(self.framep12, text= "√-1", bd = 2, background = "#32e644", command = self.tela_final)

        self.bot1p12.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p12.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p12.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p12.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def pfinalzoeira2(self):
        self.framep11.destroy()
        self.framep12 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep12.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp12 = tk.Label(self.framep12, text = "Qual é? Acerta aí! \n i² / i", background = "#a3e3aa" , font = 2000)
        self.labelp12.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot1p12 = tk.Button(self.framep12, text= "Vozes da sua cabeça", bd = 2, background = "#32e644", command = self.pfinalzoeira3)
        self.bot3p12 = tk.Button(self.framep12, text= "-1", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p12 = tk.Button(self.framep12, text= "√-1", bd = 2, background = "#32e644", command = self.tela_final)

        self.bot1p12.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p12.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p12.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)

    def pfinalzoeira3(self):
        self.framep11.destroy()
        self.framep12 = tk.Frame(self.tela, bd=2, bg= '#a3e3aa', highlightthickness=3, highlightbackground='#0ca678')
        self.framep12.place(relx = 0, rely = 0, relwidth= 1, relheight=1)

        self.labelp12 = tk.Label(self.framep12, text = "Ah tá bom... A matemática tem esquizofrenia \n i² / i", background = "#a3e3aa" , font = 2000)
        self.labelp12.place(relx = 0.08, rely = 0.05, relwidth = 0.8)

        self.bot2p12 = tk.Button(self.framep12, text= "Complexo demais", bd = 2, background = "#32e644", command = self.pfinalzoeira2)
        self.bot3p12 = tk.Button(self.framep12, text= "-1", bd = 2, background = "#32e644", command = self.tela_erro)
        self.bot4p12 = tk.Button(self.framep12, text= "√-1", bd = 2, background = "#32e644", command = self.tela_final)

        self.bot1p12.place(relx = 0.3, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot2p12.place(relx = 0.7, rely = 0.4, relheight = 0.07, relwidth = 0.16)
        self.bot3p12.place(relx = 0.3, rely = 0.7, relheight = 0.07, relwidth = 0.16)
        self.bot4p12.place(relx = 0.7, rely = 0.7, relheight = 0.07, relwidth = 0.16)


TelaInicial()
