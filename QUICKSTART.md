# Guide de Démarrage Rapide - Wealthfolio MCP Server

## 🚀 Installation en 5 minutes

### Prérequis

- ✅ Wealthfolio installé avec des données de portfolio
- ✅ Claude Desktop installé
- ✅ Python 3.12+ installé
- ✅ `uv` installé ([Installation](https://github.com/astral-sh/uv))

### Étape 1: Cloner le projet

```bash
cd C:\Users\<username>\dev
git clone <repository-url> WFmcp
cd WFmcp
```

### Étape 2: Installer les dépendances

```bash
uv sync
```

### Étape 3: Configurer Claude Desktop

Éditer: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "wealthfolio": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\Users\\<username>\\dev\\WFmcp",
        "run",
        "python",
        "mcp_server.py"
      ],
      "env": {
        "DB_PATH": "C:\\Users\\<username>\\AppData\\Roaming\\com.teymz.wealthfolio\\app.db"
      }
    }
  }
}
```

**Important:** Remplacer `<username>` par votre nom d'utilisateur Windows.

### Étape 4: Redémarrer Claude Desktop

1. Quitter complètement Claude Desktop (Clic droit → Quitter)
2. Relancer Claude Desktop
3. Vérifier la connexion MCP (icône 🔌 en bas à droite)

### Étape 5: Tester

Dans Claude Desktop:

```
"Montre-moi mon patrimoine total"
```

**Résultat attendu:**
```
💼 PATRIMOINE TOTAL: XXX,XXX.XX EUR
============================================================

Actifs financiers: XXX,XXX.XX EUR
Immobilier net: XXX,XXX.XX EUR (si addon installé)

RÉPARTITION GLOBALE:
  Financier: XX.X%
  Immobilier: XX.X%
```

✅ **Félicitations! Le serveur MCP est opérationnel!**

---

## 🎯 Premières commandes à essayer

### Analyse de patrimoine

```
"Quel est mon patrimoine net total?"
"Affiche mes comptes par groupe"
"Montre-moi la répartition de mes actifs"
```

### Portfolio financier

```
"Liste tous mes produits financiers avec leurs prix actuels et plus-values"
"Quelle est ma plus grande position?"
"Analyse la diversification de mon portefeuille"
"Montre-moi mes dernières transactions"
"Actualise les cotations de mes actifs"
"Donne-moi des conseils pour améliorer mon allocation d'actifs"
```

### Immobilier (si addon installé)

```
"Quelles sont mes propriétés immobilières?"
"Affiche mes crédits immobiliers"
"Calcule le tableau d'amortissement de mon crédit"
"Simule un remboursement anticipé de 10,000 EUR"
```

---

## 📊 14 outils disponibles

### Portfolio financier (7)
1. **get_portfolio_summary** - Vue d'ensemble complète
2. **get_holdings_detail** - Liste détaillée des produits avec prix, gains, diversification
3. **run_sql_query** - Requêtes personnalisées
4. **create_activity** - Ajouter des transactions
5. **create_asset** - Ajouter des actifs
6. **execute_write_query** - Requêtes d'écriture
7. **fetch_and_update_quotes** - Mise à jour des prix

### Module immobilier (6)
8. **get_real_estate_properties** - Liste des biens
9. **get_real_estate_loans** - Liste des crédits
10. **get_real_estate_summary** - Synthèse immobilière
11. **get_total_net_worth** - Patrimoine total
12. **get_loan_amortization** - Plan d'amortissement
13. **get_real_estate_valuations** - Historique valorisations

### Analyse de comptes (1)
14. **get_accounts_summary** - Analyse par groupe

---

## 🧪 Vérifier l'installation

### Test manuel

```bash
cd C:\Users\<username>\dev\WFmcp
uv run python tests/test_real_estate.py
```

**Résultat attendu:**
```
✓ PASS: Récupération des données
✓ PASS: Structure des propriétés
✓ PASS: Structure des crédits
✓ PASS: Calculs de synthèse
✓ PASS: Patrimoine net total
✓ PASS: Filtrage par propriété

Résultat: 6/6 tests réussis
🎉 Tous les tests sont passés!
```

### Tests complets

```bash
# Tests immobilier
uv run python tests/test_real_estate.py

# Tests corrections
uv run python tests/test_corrections.py

# Tests robustesse
uv run python tests/test_robustness.py
```

---

## 🔧 Dépannage

### Problème: "Base de données non trouvée"

**Solution:** Vérifier le chemin dans `claude_desktop_config.json`

```bash
# Trouver votre base Wealthfolio
dir C:\Users\<username>\AppData\Roaming\com.teymz.wealthfolio\app.db
```

### Problème: "MCP non connecté"

**Vérifications:**
1. Claude Desktop complètement redémarré?
2. Chemin `--directory` correct dans config?
3. `uv` installé et dans le PATH?
4. Logs disponibles: `%APPDATA%\Claude\logs\mcp-server-wealthfolio.log`

### Problème: "Aucune propriété/crédit trouvé"

**Normal si:**
- Addon Real Estate pas installé
- Version ancienne de Wealthfolio
- Pas encore de données immobilières

**Solution:** Les fonctions financières fonctionnent quand même!

---

## 💡 Astuces

### 1. Commandes en langage naturel

Pas besoin de syntaxe spéciale:
```
"C'est quoi mon patrimoine?"
"Combien j'ai dans mes comptes de retraite?"
"Montre mes investissements"
```

### 2. Analyse combinée

```
"Compare mes actifs financiers et mon immobilier"
"Quel est mon ratio d'endettement immobilier?"
"Affiche l'évolution de mon patrimoine"
```

### 3. Requêtes SQL personnalisées

```
"Exécute une requête SQL:
SELECT symbol, SUM(quantity) FROM activities GROUP BY symbol"
```

### 4. Mise à jour automatique des prix

```
"Mets à jour les cotations de tous mes actifs"
"Télécharge les prix des 90 derniers jours pour AAPL et MSFT"
```

---

## 📱 Compatibilité

### Versions Wealthfolio

| Version | Support | Notes |
|---------|---------|-------|
| Dernière (avec addon RE) | ✅ Complet | 13 outils |
| Sans addon RE | ✅ Partiel | 7 outils |
| Anciennes versions | ✅ Compatible | Auto-détection |

### Systèmes d'exploitation

| OS | Support | Notes |
|----|---------|-------|
| Windows 10/11 | ✅ Testé | Configuration ci-dessus |
| macOS | ✅ Compatible | Adapter les chemins |
| Linux | ✅ Compatible | Adapter les chemins |

---

## 🔐 Sécurité

### Données locales uniquement

✅ Vos données **ne quittent jamais** votre ordinateur
✅ Communication via stdio (pas de réseau)
✅ Aucune donnée envoyée à des serveurs tiers

### Opérations d'écriture sécurisées

✅ Validation des entrées
✅ Confirmation requise pour les modifications
✅ Pas de DROP/TRUNCATE autorisé
✅ Rollback automatique en cas d'erreur

### Recommandations

1. **Sauvegarder** votre base Wealthfolio avant d'utiliser les fonctions d'écriture
2. **Tester** avec des petites opérations d'abord
3. **Vérifier** les résultats dans Wealthfolio après chaque modification

---

## 📚 Documentation complète

- **[CLAUDE.md](CLAUDE.md)** - Guide technique pour développeurs
- **[README.md](README.md)** - Vue d'ensemble du projet
- **[CHANGELOG.md](CHANGELOG.md)** - Historique des versions
- **[CORRECTIONS.md](CORRECTIONS.md)** - Bugs corrigés
- **[ROBUSTNESS.md](ROBUSTNESS.md)** - Guide de robustesse

---

## 🆘 Support

### Problèmes courants

Consultez la section Dépannage ci-dessus ou:

1. Vérifier les logs: `%APPDATA%\Claude\logs\`
2. Lancer les tests: `uv run python tests/test_*.py`
3. Consulter la documentation

### Rapporter un bug

Inclure dans votre rapport:
- Version de Wealthfolio
- Addon Real Estate installé? (Oui/Non)
- Système d'exploitation
- Message d'erreur complet
- Logs pertinents

---

## 🎉 Prêt à commencer!

Vous êtes maintenant prêt à analyser votre patrimoine avec l'IA!

**Première commande suggérée:**
```
"Fais-moi un résumé complet de mon patrimoine avec des recommandations"
```

Claude analysera:
- 💼 Votre patrimoine total
- 📊 La répartition de vos actifs
- 🏠 Vos biens immobiliers (si addon installé)
- 💰 Vos crédits et leur coût
- 📈 Des suggestions d'optimisation

**Bonne analyse!** 🚀
