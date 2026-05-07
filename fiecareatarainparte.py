import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import unicodedata

nume_fisier = 'Book13.xlsx'

try:
    df = pd.read_excel(nume_fisier)
    coloana_tari = df.columns[0] 
    
    def _normalize_key(name: str) -> str:
        s = name.strip().lower()
        s = " ".join(s.split())
        s = unicodedata.normalize("NFD", s)
        s = "".join(ch for ch in s if not unicodedata.combining(ch))
        return s

    counts = {}
    display_name = {}
    for intrare in df[coloana_tari].dropna():
        for tara in str(intrare).split(','):
            tara_raw = tara.strip()
            if not tara_raw:
                continue
            key = _normalize_key(tara_raw)
            counts[key] = counts.get(key, 0) + 1
            # Preferăm o formă de afișare cu diacritice dacă apare, altfel păstrăm ce a venit (titlu)
            if key not in display_name:
                display_name[key] = tara_raw
            else:
                existing = display_name[key]
                if any(ord(c) > 127 for c in tara_raw) and not any(ord(c) > 127 for c in existing):
                    display_name[key] = tara_raw

    # Construim seria pentru Pandas folosind etichete afișabile uniforme
    display_counts = {display_name.get(k, k.title()): v for k, v in counts.items()}
    seria_tari = pd.Series(display_counts).sort_values(ascending=False)
    total_raspunsuri = seria_tari.sum()
    
    # 2. Separăm: peste 2% și sub 2%
    limită_procent = 0.02
    principale = seria_tari[seria_tari / total_raspunsuri >= limită_procent]
    altele_seria = seria_tari[seria_tari / total_raspunsuri < limită_procent]
    
    # Date pentru grafic
    date_grafic = principale.copy()
    if not altele_seria.empty:
        date_grafic['Altele'] = altele_seria.sum()
    
    # 3. Pregătim figură mai lată pentru a face loc legendei
    fig, ax = plt.subplots(figsize=(16, 9))
    culori = sns.color_palette('pastel')[0:len(date_grafic)]

    # Desenăm graficul
    wedges, texts, autotexts = ax.pie(
        date_grafic, 
        labels=date_grafic.index, 
        autopct='%1.1f%%',
        startangle=140, 
        colors=culori,
        pctdistance=0.75,
        explode=[0.1 if label == 'Altele' else 0 for label in date_grafic.index]
    )

    # Stil Donut
    centre_circle = plt.Circle((0,0), 0.60, fc='white')
    ax.add_artist(centre_circle)

    # 4. Creăm lista pentru legendă pe 2 coloane
    # Formatăm etichetele pentru legenda "Altele"
    labels_altele = [f"{tara}: {count}" for tara, count in altele_seria.items()]
    
    if labels_altele:
        # Adăugăm legenda în partea de jos sau dreapta
        leg = ax.legend(
            labels_altele, 
            title="Țări incluse în 'Altele' (Sub 2%)",
            loc="upper center",
            bbox_to_anchor=(0.5, -0.05), # O poziționăm sub grafic
            ncol=2,                      # DISTRIBUIRE PE 2 COLOANE
            fontsize=9,
            frameon=True,
            shadow=True
        )
        leg.get_title().set_fontweight('bold')

    plt.title(f"Distribuție Destinații\n(Total mențiuni: {total_raspunsuri})", fontsize=16, fontweight='bold', pad=20)
    plt.axis('equal')
    
    plt.tight_layout()
    plt.savefig("grafic_tari_2_coloane.png", bbox_inches='tight') # bbox_inches previne tăierea legendei
    plt.show()

    print(f"Grafic generat. Categoria 'Altele' conține {len(altele_seria)} țări.")

except Exception as e:
    print(f"Eroare: {e}")