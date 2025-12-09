import csv 
import os #Funções do sistema operacional. 
import tkinter as tk 
Dados_fretes = "Dados_fretes.csv"
campos_fretes = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]

#Adicionar_registro_frete


#Abrir formulário frete
def abrir_formulario_frete():
    popup_frete = tk.Toplevel()
    popup_frete.title("Adicionar fretes")
    popup_frete.geometry("350x350")
    
    labels_fretes  = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]
    fretes = {}
    #Vou sequenciar campos com dados: 
    for campo_dados in labels_fretes:
        tk.Label(popup_frete,text=campo_dados).pack(pady=5)#Cria todos os textos para o usuário. 
        entrada_fretes = tk.Entry(popup_frete)#Entry é o input(Caixa de text)
        entrada_fretes.pack()#Sem o pack não funciona. 
        fretes[campo_dados] = entrada_fretes
    
    def salvar(): 
        dados = {campo_dados:   fretes[campo_dados].get() for campo_dados in fretes}
        add_fretes(dados)
        popup_frete.destroy()#Fecha a janela automaticamente
    
    tk.Button(popup_frete,text="Salvar",pady=20,command=salvar).pack(pady=10)
    tk.Button(popup_frete,text="Limpar",pady=20).pack(pady=10)

def add_fretes(registro):
    #Manipular o arquivo
    arquivo = os.path.isfile(Dados_fretes)
    #Adicionando valores: 
    #Sempre que usamos o with open informamos: arquivo, modo, novas linhas, utf-8

    with open(Dados_fretes,"a", newline="",encoding="utf-8") as arquivo_fretes: #"a" significa append(). 
        escrever = csv.DictWriter(arquivo_fretes,fieldnames=campos_fretes)
        escrever.writerow(registro)
        
        
        
    