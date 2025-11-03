import json
from typing import Dict, List
from dataclasses import dataclass, asdict

@dataclass
class SousSection:
    titre: str
    points_cles: List[str]

@dataclass
class Section:
    numero: str
    titre: str
    description: str
    sous_sections: List[SousSection]

class PlanFiscaliteParticipatif:
    def __init__(self):
        self.titre = "Fiscalité des produits participatifs au Maroc : enjeux d'équité et de compétitivité"
        self.plan = self.creer_plan()
    
    def creer_plan(self) -> List[Section]:
        """Crée le plan complet du document"""
        return [
            Section(
                numero="I",
                titre="Introduction : Contexte et problématique",
                description="Cadre général de la finance participative au Maroc",
                sous_sections=[
                    SousSection(
                        titre="Émergence de la finance participative au Maroc",
                        points_cles=[
                            "Loi bancaire 103-12 de 2014 et lancement des banques participatives",
                            "Sukuk souverains et développement du marché financier participatif",
                            "Croissance du secteur et besoins de financement alternatif"
                        ]
                    ),
                    SousSection(
                        titre="Problématique de la fiscalité",
                        points_cles=[
                            "Enjeux d'équité fiscale entre produits conventionnels et participatifs",
                            "Impact sur la compétitivité des institutions financières participatives",
                            "Nécessité d'un cadre fiscal adapté à la Charia"
                        ]
                    )
                ]
            ),
            Section(
                numero="II",
                titre="Cadre juridique et fiscal des produits participatifs",
                description="Analyse du dispositif légal et réglementaire",
                sous_sections=[
                    SousSection(
                        titre="Fondements juridiques",
                        points_cles=[
                            "Loi 103-12 relative aux établissements de crédit",
                            "Avis du Conseil supérieur des Oulémas",
                            "Circulaires de Bank Al-Maghrib",
                            "Conformité aux standards de l'AAOIFI"
                        ]
                    ),
                    SousSection(
                        titre="Régime fiscal applicable",
                        points_cles=[
                            "Impôt sur les sociétés (IS) : taux et assiette",
                            "Taxe sur la valeur ajoutée (TVA) : exonérations et taux",
                            "Droits d'enregistrement et de timbre",
                            "Taxe sur les actes et conventions (TAC)"
                        ]
                    ),
                    SousSection(
                        titre="Principales catégories de produits",
                        points_cles=[
                            "Mourabaha (vente à terme avec marge)",
                            "Ijara (crédit-bail islamique)",
                            "Moucharaka (partenariat)",
                            "Moudaraba (commandite)",
                            "Salam et Istisna'a"
                        ]
                    )
                ]
            ),
            Section(
                numero="III",
                titre="Enjeux d'équité fiscale",
                description="Comparaison avec les produits conventionnels",
                sous_sections=[
                    SousSection(
                        titre="Double imposition et surcoûts fiscaux",
                        points_cles=[
                            "Problème de double taxation dans Mourabaha et Ijara",
                            "Droits d'enregistrement multiples lors de transferts de propriété",
                            "Impact sur le coût final pour le client",
                            "Exemples chiffrés de différentiels fiscaux"
                        ]
                    ),
                    SousSection(
                        titre="Traitement fiscal discriminatoire",
                        points_cles=[
                            "Différences de traitement TVA entre produits similaires",
                            "Inégalités dans l'application des exonérations",
                            "Neutralité fiscale : principe et application",
                            "Cas pratiques de disparités"
                        ]
                    ),
                    SousSection(
                        titre="Avancées législatives récentes",
                        points_cles=[
                            "Loi de finances 2018 : exonération TVA sur Mourabaha immobilière",
                            "Loi de finances 2020 : alignement partiel des droits d'enregistrement",
                            "Mesures d'harmonisation progressives",
                            "Lacunes persistantes"
                        ]
                    )
                ]
            ),
            Section(
                numero="IV",
                titre="Enjeux de compétitivité",
                description="Impact sur le développement du secteur participatif",
                sous_sections=[
                    SousSection(
                        titre="Compétitivité prix des produits participatifs",
                        points_cles=[
                            "Analyse comparative des coûts : participatif vs conventionnel",
                            "Élasticité-prix de la demande pour les produits participatifs",
                            "Barrières à l'entrée pour les clients potentiels",
                            "Parts de marché et taux de pénétration"
                        ]
                    ),
                    SousSection(
                        titre="Attractivité pour les investisseurs",
                        points_cles=[
                            "Rendement après impôt des investissements participatifs",
                            "Fiscalité des Sukuk comparée aux obligations classiques",
                            "Incitations fiscales pour développer le marché",
                            "Expérience internationale (Malaisie, Indonésie, Turquie)"
                        ]
                    ),
                    SousSection(
                        titre="Impact sur les institutions financières",
                        points_cles=[
                            "Rentabilité des banques participatives",
                            "Contraintes réglementaires et coûts de conformité",
                            "Stratégies de développement et positionnement",
                            "Perspectives de croissance du secteur"
                        ]
                    )
                ]
            ),
            Section(
                numero="V",
                titre="Benchmarking international",
                description="Comparaison avec les meilleures pratiques mondiales",
                sous_sections=[
                    SousSection(
                        titre="Modèles fiscaux à succès",
                        points_cles=[
                            "Malaisie : neutralité fiscale totale et incitations",
                            "Royaume-Uni : adaptation du droit fiscal au participatif",
                            "Émirats Arabes Unis : régime fiscal favorable",
                            "Indonésie et Turquie : évolution récente"
                        ]
                    ),
                    SousSection(
                        titre="Leçons pour le Maroc",
                        points_cles=[
                            "Principes de neutralité fiscale applicables",
                            "Mécanismes d'incitation efficaces",
                            "Adaptation progressive vs réforme globale",
                            "Prise en compte du contexte marocain"
                        ]
                    )
                ]
            ),
            Section(
                numero="VI",
                titre="Recommandations et perspectives",
                description="Propositions pour un cadre fiscal optimal",
                sous_sections=[
                    SousSection(
                        titre="Réformes fiscales prioritaires",
                        points_cles=[
                            "Élimination complète de la double taxation",
                            "Harmonisation TVA tous produits participatifs",
                            "Simplification des droits d'enregistrement",
                            "Clarification des textes fiscaux"
                        ]
                    ),
                    SousSection(
                        titre="Mesures incitatives",
                        points_cles=[
                            "Exonérations ciblées pour développer certains segments",
                            "Incitations fiscales pour l'émission de Sukuk",
                            "Avantages pour financement de secteurs stratégiques",
                            "Déductions fiscales pour produits participatifs sociaux"
                        ]
                    ),
                    SousSection(
                        titre="Cadre institutionnel",
                        points_cles=[
                            "Renforcement de la coordination DGI-Bank Al-Maghrib",
                            "Formation des agents fiscaux aux spécificités participatives",
                            "Création d'une cellule fiscale spécialisée",
                            "Dialogue public-privé régulier"
                        ]
                    ),
                    SousSection(
                        titre="Vision à moyen et long terme",
                        points_cles=[
                            "Objectifs de part de marché du secteur participatif",
                            "Contribution au financement de l'économie nationale",
                            "Positionnement du Maroc comme hub régional",
                            "Développement de l'innovation financière participative"
                        ]
                    )
                ]
            ),
            Section(
                numero="VII",
                titre="Conclusion",
                description="Synthèse et perspectives",
                sous_sections=[
                    SousSection(
                        titre="Synthèse des enjeux",
                        points_cles=[
                            "Nécessité d'un cadre fiscal équitable et compétitif",
                            "Équilibre entre neutralité fiscale et incitations",
                            "Importance stratégique du secteur participatif"
                        ]
                    ),
                    SousSection(
                        titre="Perspectives d'évolution",
                        points_cles=[
                            "Dynamique positive mais réformes à poursuivre",
                            "Potentiel de croissance du secteur",
                            "Rôle dans l'inclusion financière et le développement économique"
                        ]
                    )
                ]
            )
        ]
    
    def afficher_plan_complet(self):
        """Affiche le plan complet avec hiérarchie"""
        print("=" * 80)
        print(f"{self.titre.upper()}")
        print("=" * 80)
        print()
        
        for section in self.plan:
            print(f"\n{section.numero}. {section.titre}")
            print(f"   {section.description}")
            print("-" * 80)
            
            for i, ss in enumerate(section.sous_sections, 1):
                print(f"\n   {section.numero}.{i} {ss.titre}")
                for point in ss.points_cles:
                    print(f"      • {point}")
    
    def afficher_sommaire(self):
        """Affiche un sommaire synthétique"""
        print("=" * 80)
        print(f"SOMMAIRE - {self.titre}")
        print("=" * 80)
        print()
        
        for section in self.plan:
            print(f"{section.numero}. {section.titre}")
            for i, ss in enumerate(section.sous_sections, 1):
                print(f"   {section.numero}.{i} {ss.titre}")
        print()
    
    def exporter_json(self, fichier="plan_fiscalite_participatif.json"):
        """Exporte le plan en format JSON"""
        data = {
            "titre": self.titre,
            "sections": [
                {
                    "numero": s.numero,
                    "titre": s.titre,
                    "description": s.description,
                    "sous_sections": [
                        {
                            "titre": ss.titre,
                            "points_cles": ss.points_cles
                        } for ss in s.sous_sections
                    ]
                } for s in self.plan
            ]
        }
        
        with open(fichier, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"✓ Plan exporté vers {fichier}")
    
    def generer_statistiques(self):
        """Génère des statistiques sur le plan"""
        total_sections = len(self.plan)
        total_sous_sections = sum(len(s.sous_sections) for s in self.plan)
        total_points = sum(
            len(ss.points_cles) 
            for s in self.plan 
            for ss in s.sous_sections
        )
        
        print("\n" + "=" * 80)
        print("STATISTIQUES DU PLAN")
        print("=" * 80)
        print(f"Nombre de sections principales : {total_sections}")
        print(f"Nombre de sous-sections : {total_sous_sections}")
        print(f"Nombre total de points clés : {total_points}")
        print(f"Moyenne de points par sous-section : {total_points/total_sous_sections:.1f}")
    
    def rechercher(self, mot_cle: str):
        """Recherche un mot-clé dans le plan"""
        mot_cle = mot_cle.lower()
        resultats = []
        
        for section in self.plan:
            if mot_cle in section.titre.lower() or mot_cle in section.description.lower():
                resultats.append(f"Section {section.numero}: {section.titre}")
            
            for ss in section.sous_sections:
                if mot_cle in ss.titre.lower():
                    resultats.append(f"  → {ss.titre}")
                for point in ss.points_cles:
                    if mot_cle in point.lower():
                        resultats.append(f"    • {point}")
        
        if resultats:
            print(f"\n🔍 Résultats pour '{mot_cle}':")
            for r in resultats:
                print(r)
        else:
            print(f"\n❌ Aucun résultat pour '{mot_cle}'")


# Programme principal
if __name__ == "__main__":
    # Création du plan
    plan = PlanFiscaliteParticipatif()
    
    # Affichage du sommaire
    plan.afficher_sommaire()
    
    print("\n" + "=" * 80)
    print("PLAN DÉTAILLÉ")
    print("=" * 80)
    
    # Affichage du plan complet
    plan.afficher_plan_complet()
    
    # Statistiques
    plan.generer_statistiques()
    
    # Export JSON
    plan.exporter_json()
    
    # Exemples de recherche
    print("\n" + "=" * 80)
    print("EXEMPLES DE RECHERCHE")
    print("=" * 80)
    plan.rechercher("TVA")
    plan.rechercher("Mourabaha")
    plan.rechercher("compétitivité")