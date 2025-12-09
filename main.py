import tkinter as tk
#tkinter é uma biblioteca gráfica para python. 
from tkinter import ttk
#O ttk  é os widgets  do python(coisas que você pode interagir)
from  funcoes import *
#Criando a interface. 
root = tk.Tk() #Cria a tela principal do sistema.
root.title("Projeto Scrum - Logistica")
root.geometry("400x300") #Determina o tamanho da tela(largura x altura)

# --- CABECALHO ---
cabecalho = ttk.Label(
    #Qual tela ele vai:
    root, 
    #Qual informação:
    text= "Logitica Alpha",
    #Qual a fonte:
    font=("Calibri",20,"bold")
)
#Atribuir na tela: 
cabecalho.pack(pady = 20)

#---FIM CABECALHO ---

#---INFORMACAO---

subtitulo = ttk.Label(
    root,
    text = "Frete mais rápido é aqui",
    font =("Calibri",12,"italic")                      
)

subtitulo.pack(pady = 5 )
#---FIM INFORMACAO

#Criando a área dos botões. 
tela_btn = ttk.Frame(root)
#Espaços entre os botões
tela_btn.pack(pady=20)
#Criando os botões
btn_ver_frete = ttk.Button(tela_btn,text="Ver Fretes") #ttk.Button - Onde e o texto. 
btn_add_frete = ttk.Button(tela_btn,text="ADD frete",command=abrir_formulario_frete)#Command atribui uma função. 
btn_ver_cliente = ttk.Button(tela_btn,text="Ver Clientes")
btn_add_cliente = ttk.Button(tela_btn,text="ADD Cliente")

#Exibir os botões|Eu crio uma tabela e indico qual linha e coluna vai exibir
btn_ver_frete.grid(row=0,column=0,pady=10,padx=10)
btn_add_frete.grid(row=1,column=0,pady=10,padx=10)
btn_ver_cliente.grid(row=0,column=1,pady=10,padx=10)
btn_add_cliente.grid(row=1,column=1,pady=10,padx=10)

root.mainloop()#Para ver a tela. 