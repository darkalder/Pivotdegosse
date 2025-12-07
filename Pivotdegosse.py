import copy

SECOND_MEMBRE = []
SYSTEME = []

PIVOT = [0,0]


def affiche_systeme():
    for i in range(len(SYSTEME)):
        #print(f"i:{i}")
        print(f"{SYSTEME[i]} = {SECOND_MEMBRE[i]}")
    print("\n")
    

def recup_systeme():
    """ Mets dans SYSTEME les rentrés utilisateur
    """
    nombre_inconnu = int(input("Quel nombre d'inconnu:\t"))
    nombre_ligne = int(input("Quel nombre de ligne:\t"))
    
    ligne = [0]*nombre_inconnu
    for i in range(nombre_ligne):
        SYSTEME.append(ligne.copy())
    for _ in range(nombre_inconnu):
        SECOND_MEMBRE.append(0)
    #print(f"SECONDE MEMBRE:{SECOND_MEMBRE}\nnombreligne:{nombre_ligne}")
    
    for i in range(nombre_ligne):
        for j in range(nombre_inconnu):
            SYSTEME[i][j]=float(input(f"Coefficient {j+1}-ème inconnue {i+1}-ème ligne:\t"))
        SECOND_MEMBRE[i]=float(input(f"Valeur second membre {i+1}-ème ligne d'équation:\t"))
        print(SECOND_MEMBRE)



def swap_2_lines(i:int, j:int)->None:
    """ échange la ligne i avec la ligne j 
    """
    temp = copy.deepcopy(SYSTEME)
    SYSTEME[i]=copy.deepcopy(temp[j])
    SYSTEME[j]=copy.deepcopy(temp[i])
    temp2=SECOND_MEMBRE.copy()
    SECOND_MEMBRE[i]=temp2[j]
    SECOND_MEMBRE[j]=temp2[i]
    
    
def multiplier_ligne_par_scalaire(i:int, multiple:float):
    temp1 = SYSTEME[i].copy()
    temp2 = copy.deepcopy(SECOND_MEMBRE)
    for j in range(len(SYSTEME[i])):
        SYSTEME[i][j]= temp1[j] * multiple
        SECOND_MEMBRE[i] = temp2[i]*multiple
    
    

    
    
def ajouter_multiple_ligne(arrive:int, depart:int, multiple:float):
    """ à_remplacer_par_ce_que_fait_la_fonction

    Précondition : 
    Exemple(s) :
    $$$ 
    """
    # SYSTEME
    temp_ligne_sys_dep = SYSTEME[depart].copy()
    for i in range(len(temp_ligne_sys_dep)):
        temp_ligne_sys_dep[i]= temp_ligne_sys_dep[i]*multiple
    temp_ligne_sys_arr = SYSTEME[arrive].copy()
    for i in range(len(temp_ligne_sys_arr)):
        temp_ligne_sys_arr[i] += temp_ligne_sys_dep[i]
    SYSTEME[arrive] = temp_ligne_sys_arr.copy()
    
    # SECOND-MEMBRE
    second_membre_temp = SECOND_MEMBRE.copy()
    SECOND_MEMBRE[arrive] += SECOND_MEMBRE[depart] * multiple
    
    
def prendre_colonne(colonne:int)->list[float]:
    res = []
    for l in SYSTEME:
        res.append(l[colonne])
    return res
    
'''
def verifie_zero_ordonnee(colonne_l:list[float])->bool:
    """ Vérfie que touts les zéros sont en bas
    Exemple(s) :
    $$$ verifie_zero_ordonnee([1,2,3,4,0,0,0])
    True
    $$$ verifie_zero_ordonnee([1,2,3,0,2,3,4])
    False
    $$$ verifie_zero_ordonnee([1,2,3,0,5,6,0,0])
    False
    $$$ verifie_zero_ordonnee([2.0,0.0,8.0])
    False 
    """
    taille = len(colonne_l)
    for i in range(taille-1,0,-1):
        if colonne_l[i]!=0.0 and colonne_l[i-1] == 0.0:          
            return False
    return True
 '''   
    
def rearrange(num_colonne:int):
    """ prend le 0 égal au pivot et le mets à la fin.
    """
    compteur_de_0=-1
    while SYSTEME[PIVOT[0]][PIVOT[1]] == 0:
        compteur_de_0 += 1
        swap_2_lines(PIVOT[0], len(SYSTEME)-1)
        print("J'ai réarrangé la matrice")
        affiche_systeme()
        


def annuler_ligne_dessous_pivot():
    colonne = PIVOT[1]
    ligne = PIVOT[0] + 1
    while ligne < len(SYSTEME):
        #print(f"débuguage: je divise le multiple par {SYSTEME[PIVOT[0]][PIVOT[1]]}, PIVOT={PIVOT}")
        #print(f"Je vais appeler ajouter_multiple_ligne avec comme paramètre:\narrivé:{ligne}\ndépart:{PIVOT[0]}\multiple:{-(SYSTEME[ligne][colonne]/SYSTEME[PIVOT[0]][PIVOT[1]])}")
        ajouter_multiple_ligne(ligne, PIVOT[0],-(SYSTEME[ligne][colonne]/SYSTEME[PIVOT[0]][PIVOT[1]]))
        ligne += 1
        print(f"J'annule la ligne {ligne} à partir de la colonne {colonne+1}")
        affiche_systeme()
    
    
def arranger_la_matrice():
    while PIVOT[0]<len(SYSTEME) and PIVOT[1]<len(SYSTEME[0]):
        rearrange(PIVOT[0])
        if SYSTEME[PIVOT[0]][PIVOT[1]] != 0:
            annuler_ligne_dessous_pivot()
            PIVOT[1] += 1
            PIVOT[0] += 1
        else:
            PIVOT[1] += 1
        print(f"PIVOT:{PIVOT}\n")
        
            
    
    
def remonter_la_matrice():
    '''Ne marche que si la matrice est parfaitement carré'''
    ligne = len(SYSTEME) -1
    while ligne>0:
        multiplier_ligne_par_scalaire(ligne, 1/SYSTEME[ligne][ligne])
        print(f"Je simplifie ligne {ligne+1}")
        affiche_systeme()
        for i in range(ligne-1,-1,-1):
            ajouter_multiple_ligne(i,ligne, -SYSTEME[i][ligne])
        ligne -=1
        affiche_systeme()
    multiplier_ligne_par_scalaire(0,1/SYSTEME[0][0])
    


def main():
    recup_systeme()
    affiche_systeme()
    arranger_la_matrice()
    if len(SYSTEME) == len(SYSTEME[0]):
        remonter_la_matrice()
    affiche_systeme()


if __name__ == "__main__":
    main()
    
    



    