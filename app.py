import datetime
import webbrowser
#começo do codigo 
while True:
    nome = input("Qual é o seu nome chefe? ")
    if nome.strip():
        print(f"Olá, {nome}! Seja bem-vindo ao seu assistente pessoal.")
        break
    else:
        print("Por favor, insira um nome válido.")
resposta = input ("Como você está chefe? ")
if any(palavra in resposta for palavra in ["bem", "feliz", "ótimo", "bom"]):
    print("Que bom que você está bem chefe")

elif any(palavra in resposta for palavra in ["mal", "triste", "ruim", "pessimo"]):
    print("Que pena que você esta mal, espero poder te ajudar")


print("No que eu posso te ajudar chefe? Se você tiver alguma duvida digite 'ajuda' para ver os comandos.\n")
#opções de comando
while True:
    comando = input("Você: ").lower()

    if comando == "ajuda":
        print("""
Comandos disponíveis:
- horas
- data
- youtube
- google
- calcular
- previsão do tempo
- musica              
- sair
""")
#detalhes de comandos de horas
    elif "horas" in comando:
        hora = datetime.datetime.now().strftime("%H:%M")
        print("Assistente: Agora são", hora)


#detalhe de data
    elif "data" in comando:
        data = datetime.datetime.now().strftime("%d/%m/%Y")
        print("Assistente: Hoje é", data)


#detalhe do yotube
    elif "youtube" in comando:
        print("Assistente: Abrindo YouTube...")
        webbrowser.open("https://youtube.com")


# detalhe do google
    elif "google" in comando:
     print("Assistente: Abrindo Google...")
     webbrowser.open("https://google.com")

# calculadora


# previsao do tempo
    elif "previsão do tempo" in comando:
       print("Assistente: Abrindo previsão do tempo...")
       webbrowser.open("https://www.google.com/search?q=previsão+do+tempo")




#musica
    elif "tocar musica" in comando:
       musica = input("qual musica voce quer ouvir? ")
       webbrowser.open(f"https://open.spotify.com/search/{musica}")


   
    if "sair" in comando:
     print("Assistente: Até mais chefe!")
     break
             
          
        
    
    





