import pandas as pd

# Dataset from TP4
def get_dataset():
    data = {
        'Auteur':   ['inconnu','inconnu','inconnu','inconnu','inconnu','inconnu',
                     'connu',  'connu',  'connu',  'connu',  'connu',  'connu'],
        'MotCles':  ['oui','oui','non','non','non','oui',
                     'oui','non','oui','non','oui','non'],
        'HTML':     ['oui','non','oui','non','oui','non',
                     'oui','oui','non','non','oui','non'],
        'Majuscule':['oui','non','oui','non','non','non',
                     'oui','oui','non','oui','non','non'],
        'Spam':     ['oui','oui','oui','oui','oui','oui',
                     'non','non','non','non','non','non'],
    }
    return pd.DataFrame(data)

# Manual tree from TP4
def predict_manual(row):
    if row['Auteur'] == 'connu':
        return 'non'
    if row['Majuscule'] == 'oui':
        return 'oui'
    if row['HTML'] == 'oui':
        return 'oui'
    return 'non'

# Tree path explanation
def get_tree_path(auteur, majuscule, html):
    steps = []
    if auteur == 'connu':
        steps.append(("✅ Auteur connu", "Chemin → Non-Spam", "safe"))
        return steps, "non"
    else:
        steps.append(("❓ Auteur inconnu", "Continuer l'analyse...", "active"))

    if majuscule == 'oui':
        steps.append(("🔠 Majuscules excessives", "Signal fort de spam !", "spam"))
        return steps, "oui"
    else:
        steps.append(("✅ Pas de majuscules excessives", "Continuer...", "active"))

    if html == 'oui':
        steps.append(("📧 Contenu HTML détecté", "Probable spam", "spam"))
        return steps, "oui"
    else:
        steps.append(("✅ Pas de HTML suspect", "Probablement légitime", "safe"))
        return steps, "non"
