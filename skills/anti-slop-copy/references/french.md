# French tells: full tables

Contents: 1. Lexical | 2. Structures transferred from English | 3. Calques (official rulings) | 4. Typography | 5. Register | 6. Legal | 7. Avant/après | 8. Confidence

Apply the universal rules in SKILL.md first. No corpus study of French marketing copy written by LLMs exists; most French word tells below are practitioner or vendor lists. Measured French data is thin (Juzek 2026 lists insister, marquer, importance, nécessité, innovant as AI-associated; Guo et al. show LLM French carries an "English accent"). The strongest French-specific signals are typography, register and calques, not words.

## 1. Lexical

| Tell | Exemple | Fix |
|---|---|---|
| Adjectifs d'importance | « un enjeu crucial », « essentiel », « fondamental », « incontournable » | Le fait qui rend la chose importante : chiffre, échéance, coût |
| Verbes de voyage | « plongeons dans », « explorons », « embarquez pour », « plongez au cœur de » | Commencer par la première vraie information |
| Ouvertures creuses | « Dans un monde en constante évolution », « À l'ère du numérique », « À l'heure où… » | Ouvrir sur un fait daté |
| Importance annoncée | « Il est important de noter que », « Il est essentiel de », « Force est de constater » | Dire la chose |
| Verbes hyperboliques | « révolutionner », « sublimer », « booster », « transformer », « libérer le potentiel » | Le changement mesurable |
| « véritable » + nom | « un véritable allié », « une véritable révolution » | Supprimer « véritable » ; si le nom ne tient plus, il était creux |
| Lecteur universel | « Que vous soyez débutant ou expert », « Que ce soit pour le travail ou les loisirs » | Un seul segment |
| Annonce du contenu | « Dans cet article, nous allons voir… » | Donner la réponse tout de suite |
| Connecteurs en série | « De plus », « Par ailleurs », « En effet », « Néanmoins » en tête de chaque paragraphe | Laisser la logique porter |
| Clôtures | « En conclusion », « En somme », « N'hésitez pas à… » (ce dernier est aussi de la politesse normale : faible seul) | Finir sur le dernier fait utile ou l'action précise |
| CTA « Découvrez » partout | « Découvrez notre collection » | Ce que le lecteur obtient : « Voir les 6 modèles » |
| Mots de vendeurs (VENDOR, Pangram FR) | « mosaïque haute en couleur », « tapisserie », « comme un puissant rappel », « nature complexe » | Décrire la chose réelle |
| Absence totale de connecteurs oraux | jamais de « du coup », « sauf que », « n'empêche » dans un registre familier | Les utiliser là où on les dirait (registre familier seulement) |

## 2. Structures transferred from English

| Tell | Exemple | Fix |
|---|---|---|
| Parallélisme négatif | « Ce n'est pas un simple produit, c'est un art de vivre. » ; « Il ne s'agit pas seulement de X, mais de Y. » | Dire Y. VENDOR (Magic Post 2026) : ce tour coûte environ 9 % de visibilité sur LinkedIn |
| Triade de fragments | « Pas de blabla. Pas de promesses. Juste des résultats. » | Une phrase complète avec un chiffre |
| Question-révélation | « Le résultat ? Des ventes en hausse. », « Le secret ? » | « Les ventes ont augmenté de 18 % en mars. » |
| Accroche « Voici » | « Voici comment… », « Voici ce que personne ne vous dit » | VENDOR (Magic Post) : environ -9,7 % de visibilité LinkedIn. Commencer par le fait |
| Calques d'expressions | « jouer un rôle clé », « faire la différence », « au cœur de » | Dire ce que ça fait |
| Accumulation de noms | « solution plateforme innovante intelligente » | Prépositions : « une plateforme pour gérer les commandes » |
| Queues au gérondif | « …en optimisant, en réduisant, en boostant » | Une phrase, un fait |
| Morale finale | « La leçon ? La constance paie. » | Finir sur un fait ou une action |

## 3. Calques (official rulings, Académie française « Dire, ne pas dire » and OQLF)

These are long-standing human errors too; they signal English priors, which models amplify.

| Calque | Préférer |
|---|---|
| impacter | affecter, toucher, avoir des conséquences sur |
| adresser un problème, une question | aborder, traiter, examiner, régler |
| faire (du) sens | avoir du sens, être logique |
| définitivement (au sens de "definitely") | assurément, vraiment, absolument |
| opportunité (au sens d'« occasion ») | occasion |
| initier (au sens de « lancer ») | commencer, lancer, engager |
| être en charge de | être chargé de, être responsable de |
| supporter (au sens d'« encourager ») | soutenir, encourager, appuyer |
| délivrer (des informations) | donner, fournir, communiquer |
| digital | numérique (l'OQLF déconseille « digital » ; courant en France, à juger selon le marché) |
| Lundi, Janvier en milieu de phrase | lundi, janvier |
| « Vous » en majuscule en milieu de phrase | vous (sauf charte maison) |

## 4. Typography (France norm unless the client is in Québec)

| Règle | Faux | Juste |
|---|---|---|
| Espace insécable (U+00A0) avant « : » et « % » (France et Québec) | « Profitez-en: -20% » | « Profitez-en : -20 % » |
| Espace insécable avant ; ! ? (France ; l'OQLF accepte aucune espace ou une fine) | « Offre limitée! » | « Offre limitée ! » |
| Guillemets français avec insécables à l'intérieur | "offre limitée" | « offre limitée » |
| Pas de Title Case : majuscule au premier mot et aux noms propres | « Comment Booster Vos Ventes » | « Comment augmenter vos ventes » |
| Chiffres : virgule décimale, symbole après | « 4.5 », « $50 », « €50 » | « 4,5 », « 50 € » |
| Pas de tiret cadratin pour les incises | notre outil [tiret] conçu pour les équipes [tiret] fonctionne | virgules ou parenthèses |
| Accents sur les capitales | « ECOLE », « A partir de » | « ÉCOLE », « À partir de » |

When writing to HTML or a CMS, use the real U+00A0 character (or `&nbsp;`), not an ordinary space, so the punctuation never wraps onto the next line. For SMS, GSM-7 encoding overrides typography (no « », no non-GSM characters), or the message costs more segments.

## 5. Register

| Problème | Exemple | Fix |
|---|---|---|
| Mélange tu/vous | « Vous êtes prêt ? Booste ton quotidien. » | Fixer une forme et vérifier chaque phrase, CTA, objet d'email et pied de page |
| Voix corporate | « Nous avons le plaisir de vous informer que… » | Dire comme le fondateur le dirait au téléphone |
| Enthousiasme américain traduit | « Nous sommes ravis de vous annoncer… », « Excitant !!! » | Un fait, au plus un point d'exclamation |
| Superlatifs sans preuve | « la meilleure solution du marché » | Affirmation prouvée (et risque juridique, voir 6) |
| Style LinkedIn émojis | « 🚀 Gain de temps ✅ Résultat » | Un paragraphe avec un exemple réel. VENDOR : la mise en forme lourde coûte jusqu'à 13 % de visibilité en français contre 5 % en anglais |
| Fausse familiarité | « Soyons honnêtes… » | Être concret plutôt que l'annoncer |

## 6. Legal (France and EU, not legal advice)

- Fake or AI-invented reviews, testimonials and customers are a misleading commercial practice (Code de la consommation L121-4 points 27° and 28°), punishable under L132-2 by up to 2 years and 300 000 €, or 5 years and 750 000 € when committed online. If reviews are displayed, the site must say whether and how they are checked (L111-7-2).
- Unproven superlatives and comparisons are misleading practices too (L121-1, L121-2).
- EU AI Act art. 50 (applies since 2 Aug 2026): deployers must disclose AI-generated text published to inform the public on matters of public interest, **except** when it went through human review or editorial control with someone holding editorial responsibility. Ordinary marketing copy reviewed by a human is very unlikely to need a label. AI images, voices and chatbots are more exposed. The ARPP has a labelling sheet for images and voices; the CEP (8 July 2026) found a blanket "made with AI" mention not justified.

## 7. Avant/après

- Avant : « Plongez à l'ère du numérique et révolutionnez votre gestion grâce à notre solution innovante, un véritable allié pour votre croissance. »
  Après : « Vos factures partent toutes seules le 1ᵉʳ du mois. Fini les relances à la main : en moyenne, vos clients paient en 9 jours au lieu de 31. »
- Avant : « Chère cliente, à l'approche de la fête des mères, nous sommes ravis de vous présenter notre sélection incontournable pour sublimer ce moment unique. N'hésitez pas à explorer notre collection ! »
  Après : « Fête des mères dans 9 jours. Commandez avant mardi midi, on livre à temps. 6 idées à moins de 50 €. »
- Avant : « Cette lampe n'est pas qu'un simple luminaire, c'est une véritable pièce maîtresse. Que vous soyez amateur de design ou en quête de chaleur, elle saura vous séduire. »
  Après : « Lampe en bouleau massif, 32 cm de haut, ampoule E14 fournie. Lumière chaude (2 700 K), câble textile de 1,8 m. Fabriquée à la main en France, garantie 2 ans. »
- Avant : « Vous êtes prêt à booster ton quotidien ? Découvrez comment notre application révolutionne la gestion de tes dépenses ! »
  Après : « Ton budget du mois en 30 secondes. Connecte ta banque, on trie tes dépenses. Gratuit 14 jours, sans carte bancaire. »

(Les chiffres sont des exemples ; utiliser les vrais.)

## 8. Confidence

| Signal | Signe d'IA ? | Faux positifs |
|---|---|---|
| Fuite de chatbot (« Bien sûr ! », « Voici une version… », markdown) | Très fort | Très rares |
| Mélange tu/vous dans un même texte | Moyen | Rare |
| Parallélisme négatif répété, triades de fragments, questions-révélations | Moyen-fort | Moyen (rhétorique classique) |
| Typo anglaise (pas d'insécables + guillemets "" + Title Case ensemble) | Moyen | Fréquent dans le web français d'avant l'IA |
| 5+ tics lexicaux de la section 1 dans un texte court | Moyen-fort | Moyen |
| Un seul « crucial », « en effet », « n'hésitez pas à » | Faible | Très fréquent |

No independent French detector benchmark exists; do not rely on detectors for French.
