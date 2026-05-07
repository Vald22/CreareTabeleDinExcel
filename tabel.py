import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


nume_fisier = 'Book13.xlsx' 

try:
    df = pd.read_excel(nume_fisier)
    
    sns.set_theme(style="whitegrid")

    for i, coloana in enumerate(df.columns):

        numaratoare = df[coloana].value_counts()
        
  
        plt.figure(figsize=(12, 6))
        
  
        ax = sns.barplot(
            x=numaratoare.values, 
            y=numaratoare.index, 
            palette="viridis",
            hue=numaratoare.index, 
            legend=False
        )
        
        # Adăugăm titlu și etichete
        titlu_grafic = (coloana[:75] + '..') if len(coloana) > 75 else coloana
        plt.title(f"Rezultate: {titlu_grafic}", fontsize=14, fontweight='bold', pad=20)
        plt.xlabel("Număr de persoane", fontsize=12)
        plt.ylabel("") 
 
        for container in ax.containers:
            ax.bar_label(container, padding=5, fontsize=10, fontweight='bold')

        
        plt.tight_layout()
        

        plt.savefig(f"grafic_intrebarea_{i+1}.png")
        

        plt.show()
        
    print("Graficele au fost generate, salvate și afișate cu succes!")

except FileNotFoundError:
    print(f"Eroare: Nu am găsit fișierul '{nume_fisier}'. Asigură-te că e în același folder cu scriptul.")
except Exception as e:
    print(f"A apărut o eroare: {e}")