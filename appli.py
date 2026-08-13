
user_id = str(input("veiller entrer votre nom s'il vous plait: "))
print("Bienvenue M. ",user_id)
print("\t \t bienvenue chez MEECH ")
user_id = "niko"
user_mdp = "1234"
sign = 0

while sign !=1 and sign !=2:
    try :
        sign = int(input("entrer 1 si vous voulez vous inscrire ou 2 si vous voulez vous connecter: "))
    except ValueError :
        print("valeur invalide")
    else:
        if sign != 1 and sign != 2:
            print("valeur invalid !!!")

if sign == 1:
    print("\t INSCRIPTION")
    user_id = str(input("entrer votre nom d'utilisateur: "))
    user_mdp = str(input("entrer votre mot de passe: "))
    print("\t inscription reussite bienvenue \n \t \t",user_id)

elif sign == 2 :
    connect = False
    while not connect :   
        print("\t CONNEXION")
        sign_id = str(input("entrer votre nom d'utilisateur: "))
        sign_mdp = str(input("entrer votre mot de passe: "))

        if user_id == sign_id and user_mdp == sign_mdp:
            print("\t connexion reussite \n \t \t Bienvenue",user_id)
            connect = True
        else :
            print("connexion imppossible verifier vos identifiants")


print("je suis entrain de tester la fonctionalité tag")

print("jai été ajouter par la branch du issue")

