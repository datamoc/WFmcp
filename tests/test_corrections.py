"""
Test des corrections apportées au serveur MCP.
"""

import os
import sys

# Force UTF-8 encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Ajouter le répertoire parent au path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set DB_PATH before importing
os.environ['DB_PATH'] = r'C:\Users\miche\AppData\Roaming\com.teymz.wealthfolio\app.db'

from mcp_server import call_tool
import asyncio

async def test_portfolio_summary():
    """Test de get_portfolio_summary avec immobilier."""
    print("\n" + "="*80)
    print("TEST: get_portfolio_summary() - Doit inclure l'immobilier")
    print("="*80)

    result = await call_tool("get_portfolio_summary", {})
    print(result[0].text)

    # Vérifications
    text = result[0].text
    assert "PATRIMOINE TOTAL" in text, "Le titre doit mentionner PATRIMOINE TOTAL"
    assert "1,229,965" in text or "1229965" in text, "Le total doit être environ 1,23M EUR"
    assert "Actifs financiers" in text, "Doit afficher les actifs financiers"
    assert "Immobilier net" in text, "Doit afficher l'immobilier net"
    assert "RÉPARTITION GLOBALE" in text, "Doit afficher la répartition"

    print("\n✓ Test réussi!")
    return True

async def test_total_net_worth():
    """Test de get_total_net_worth."""
    print("\n" + "="*80)
    print("TEST: get_total_net_worth() - Patrimoine total")
    print("="*80)

    result = await call_tool("get_total_net_worth", {})
    print(result[0].text)

    # Vérifications
    text = result[0].text
    assert "PATRIMOINE NET" in text, "Doit mentionner PATRIMOINE NET"
    assert "1,229,965" in text or "1229965" in text, "Le total doit être environ 1,23M EUR"
    assert "968,673" in text or "968673" in text, "Actifs financiers: ~969k EUR"
    assert "261,291" in text or "261291" in text, "Immobilier net: ~261k EUR"

    print("\n✓ Test réussi!")
    return True

async def test_accounts_summary():
    """Test de get_accounts_summary."""
    print("\n" + "="*80)
    print("TEST: get_accounts_summary() - Résumé par groupe")
    print("="*80)

    result = await call_tool("get_accounts_summary", {})
    print(result[0].text)

    # Vérifications
    text = result[0].text
    assert "RÉSUMÉ PAR GROUPE DE COMPTES" in text, "Doit mentionner les groupes de comptes"
    assert "PAR GROUPE" in text, "Doit afficher les groupes"
    assert "DÉTAIL PAR COMPTE" in text, "Doit afficher le détail"

    print("\n✓ Test réussi!")
    return True

async def test_real_estate_summary():
    """Test de get_real_estate_summary."""
    print("\n" + "="*80)
    print("TEST: get_real_estate_summary() - Synthèse immobilier")
    print("="*80)

    result = await call_tool("get_real_estate_summary", {})
    print(result[0].text)

    # Vérifications
    text = result[0].text
    assert "SYNTHÈSE DU PATRIMOINE IMMOBILIER" in text
    assert "803,000" in text or "803000" in text, "Valeur propriété: 803k EUR"
    assert "541,708" in text or "541708" in text, "Dette: 542k EUR"
    assert "261,291" in text or "261291" in text, "Net: 261k EUR"

    print("\n✓ Test réussi!")
    return True

async def run_all_tests():
    """Exécute tous les tests."""
    print("\n" + "="*80)
    print("TESTS DES CORRECTIONS")
    print("="*80)

    tests = [
        ("Portfolio Summary", test_portfolio_summary),
        ("Total Net Worth", test_total_net_worth),
        ("Accounts Summary", test_accounts_summary),
        ("Real Estate Summary", test_real_estate_summary),
    ]

    results = []

    for test_name, test_func in tests:
        try:
            result = await test_func()
            results.append((test_name, True))
        except Exception as e:
            print(f"\n✗ ERREUR dans {test_name}: {str(e)}")
            import traceback
            traceback.print_exc()
            results.append((test_name, False))

    # Résumé
    print("\n" + "="*80)
    print("RÉSUMÉ DES TESTS")
    print("="*80)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")

    print(f"\nRésultat: {passed}/{total} tests réussis")

    if passed == total:
        print("\n🎉 Tous les tests sont passés!")
    else:
        print(f"\n⚠ {total - passed} test(s) échoué(s)")

if __name__ == "__main__":
    asyncio.run(run_all_tests())
