#!/usr/bin/env python3
"""Scan copy for AI-slop tells (English, French or European Portuguese).

Usage:
  python3 slop_scan.py FILE [--lang en|fr|pt|auto]
  echo "text" | python3 slop_scan.py - [--lang fr]

Reports hits by severity with line numbers. A hit is a prompt to look, not a
verdict: judge by density and by whether the line carries a specific fact.
"""
import argparse
import re
import statistics
import sys

HIGH, MED, LOW = "HIGH", "MED", "LOW"

# ---------- shared (all languages) ----------
SHARED = [
    (HIGH, r"—", "em dash: rewrite with comma, period or parentheses"),
    (HIGH, r"–", "en dash: rewrite (use 'to' / 'à' for ranges)"),
    (HIGH, r"^\s*#{1,6}\s|\*\*[^*]+\*\*", "markdown leakage (only fine if the channel renders it)"),
    (MED, r"[\U0001F680\U0001F4A1✅✨\U0001F525\U0001F449\U0001F3AF\U0001F4C8]", "emoji bullet/booster: keep only if established brand style"),
]

# ---------- English ----------
EN = [
    # chatbot leakage
    (HIGH, r"\b(certainly!|great question|i hope this (email|message) finds you( well)?|here is (a|the) (draft|revised|version)|as an ai)\b", "chatbot or template leakage"),
    (HIGH, r"\bi came across your (profile|company|website)\b", "cold-email template opener: open with a fact about the recipient"),
    # structures
    (MED, r"\b(it'?s|this is|that'?s|isn'?t|is) not (just|only|merely|simply)\b|\bisn'?t (just|only|merely)\b|\bnot just\b[^.]{0,60}\bbut\b", "negative parallelism ('not just X, it's Y'): say Y directly"),
    (MED, r"\bno \w+\.\s+no \w+\.\s+(just|only)\b", "staccato fragment triad ('No X. No Y. Just Z.')"),
    (MED, r"(^|[.!?]\s+)the (result|catch|secret|kicker|truth|best part|twist|lesson|answer)\?", "reveal question: state it plainly, number first"),
    (MED, r"\bhere'?s (the thing|why|what|the kicker|the truth|the part|how|the deal)\b", "signposting setup line: cut, put the fact in the sentence"),
    (MED, r"\b(matters because|rather than (merely|simply|relying)|is not simply|less like an? .{1,30} and more like)\b", "newer-model contrast/corrective framing"),
    (MED, r"\bin today'?s (fast-paced|digital|ever-changing|modern|competitive)|\bever-(evolving|changing) (landscape|world)\b|\bin an era of\b", "time-poor opener"),
    (MED, r"\b(let'?s dive in|let'?s explore|imagine a world where|buckle up)\b", "throat-clearing opener"),
    (MED, r"\b(in conclusion|in summary|to sum up)\b|(^|[.!?]\s+)ultimately,", "summary closer"),
    (MED, r"(^|[.!?]\s+)(moreover|furthermore|additionally),", "connective filler at sentence start"),
    (MED, r"\bready to (transform|elevate|unlock|take|level|supercharge|revolutionize)\b", "generic question CTA: name the action and what they get"),
    (MED, r"\b(unlock|elevate|empower|supercharge) (your|the)\b|\btake (your|it) .{0,20}to the next level\b", "abstract hype verb with no picturable object"),
    (MED, r"\bwhether you'?re an? .{1,40} or\b", "universal-reader hedge: write to one segment"),
    (MED, r"\bup to \d+ ?%", "faux precision: needs baseline, period and source"),
    (MED, r"\b(stands as a testament|a testament to|plays? a (pivotal|crucial|key|vital) role|game[- ]changer)\b", "significance inflation"),
    (MED, r"\b(serves as|boasts)\b", "copula avoidance: use is / has"),
    (MED, r"\b(experts say|studies show|research shows|industry reports show)\b", "vague attribution: name source and year"),
    (MED, r"\b(we'?re|we are) (thrilled|excited|delighted) to\b", "false enthusiasm"),
    # words
    (LOW, r"\b(delve[sd]?|delving|tapestry|testament|pivotal|intricate|intricacies|vibrant|meticulous(ly)?|seamless(ly)?|robust|cutting-edge|landscape|realm|leverage|foster(ing)?|showcas(e|ing)|underscore[sd]?|navigate|navigating|holistic|synergy|streamline|transformative|unparalleled|nestled|bustling)\b", "AI-associated word: needs a reason to stay"),
    (LOW, r"\b(quietly|genuinely|load-bearing|arguably|fundamentally|remarkably|incredibly)\b", "newer-model intensifier/adverb: delete and see if the sentence survives"),
]

# ---------- French ----------
FR_WORD = r"(?<![\wÀ-ÿ])"  # word boundary that respects accents
FR_END = r"(?![\wÀ-ÿ])"
def fw(p):
    return FR_WORD + p + FR_END

FR = [
    (HIGH, r"\b(bien sûr\s*!|excellente question|voici une version|en tant qu'ia)", "fuite de chatbot"),
    (MED, r"\bce n'est pas (qu'un|un simple|une simple|seulement|juste)\b|\bil ne s'agit pas (seulement|uniquement|simplement)\b|\bpas seulement .{1,60}, (mais|c'est)\b", "parallélisme négatif (« ce n'est pas X, c'est Y »)"),
    (MED, r"\bpas de [\wÀ-ÿ]+\.\s+pas de [\wÀ-ÿ]+\.\s+(juste|seulement|que)\b", "triade de fragments (« Pas de X. Pas de Y. Juste Z. »)"),
    (MED, r"(^|[.!?]\s+)(le|la) (résultat|secret|clé|vérité|leçon|morale)\s?\?", "question-révélation (« Le résultat ? »)"),
    (MED, r"\bvoici (comment|pourquoi|ce que personne)\b", "accroche « Voici… » (pénalisée sur LinkedIn selon Magic Post, donnée vendeur)"),
    (MED, r"\b(dans un monde en (constante|perpétuelle) évolution|à l'ère du (numérique|digital)|à l'heure où|dans ce monde)\b", "ouverture creuse"),
    (MED, r"\b(dans cet article,? nous allons|plongeons|plongez au cœur|embarquez pour|naviguer dans les complexités)\b", "annonce/voyage au lieu du fait"),
    (MED, r"\b(il est (important|essentiel|crucial) de (noter|souligner|comprendre)|il est essentiel de|force est de constater)\b", "importance annoncée"),
    (MED, r"\b(en conclusion|en somme|pour conclure|en définitive)\b", "conclusion-résumé"),
    (MED, r"\bque (vous soyez|tu sois|ce soit) .{1,50} ou\b", "lecteur universel : choisir un segment"),
    (MED, r"\b(jouer|joue|jouent) un rôle (clé|crucial|essentiel|majeur|central)\b", "calque « play a key role »"),
    (MED, r"\b(un|une) véritable\b", "« véritable » + nom : intensif à la place d'une preuve"),
    (MED, r"\b(révolutionne[rz]?|sublime[rz]?|booste[rz]?|libére[rz]? (le|votre|ton) potentiel)\b", "verbe hyperbolique"),
    (MED, r"\b(nous sommes|on est) (ravis|heureux|fiers) de vous (annoncer|présenter)\b", "enthousiasme de lancement traduit de l'américain"),
    (MED, r"\bjusqu'à \d+\s?%", "fausse précision : base, période et source requises"),
    # calques (normative sources: Académie / OQLF)
    (MED, r"\b(impacte[rsz]?|impacté[es]?|impactant)\b", "calque : impacter (Académie, OQLF) -> affecter, toucher"),
    (MED, r"\badresse[rz]? (un|le|ce|les|des|cette) (problème|question|enjeu|défi)", "calque : adresser un problème -> traiter, aborder"),
    (MED, r"\bfai(re|t|s) (du )?sens\b", "calque : faire (du) sens -> avoir du sens"),
    (MED, r"\bdéfinitivement\b", "calque possible de 'definitely' -> assurément, vraiment"),
    (LOW, r"\bopportunités?\b", "vérifier : opportunité au sens d'« occasion » est un anglicisme (Académie)"),
    (MED, r"\b(être|est|suis|sont|êtes) en charge de\b", "calque : être en charge de -> être chargé de"),
    (LOW, r"\b(digital|digitale|digitaux)\b", "« digital » : « numérique » préféré (OQLF ; courant en France)"),
    # words
    (LOW, r"\b(crucial|crucia(le|les|ux)|essentiel(le|les|s)?|fondamenta(l|le|les|ux)|incontournables?|tapisserie|mosaïque|au cœur de|faire la différence|n'hésitez pas à|par ailleurs|en effet|de plus|néanmoins|découvrez)\b", "tic fréquent : se justifie par la densité, pas l'occurrence isolée"),
]

FR_TYPO_CHECKS = True
MONTHS_DAYS = r"(Lundi|Mardi|Mercredi|Jeudi|Vendredi|Samedi|Dimanche|Janvier|Février|Mars|Avril|Mai|Juin|Juillet|Août|Septembre|Octobre|Novembre|Décembre)"


# ---------- European Portuguese (pt-PT) ----------
PT = [
    (HIGH, r"(^|[.!?]\s+)(claro!|com certeza!|excelente pergunta)|\b(aqui está (uma|a) (versão|proposta)|espero que este e-?mail (o|a|te) encontre bem|enquanto (modelo|ia))\b", "fuga de chatbot"),
    # structures
    (MED, r"\bnão (é|são|se trata) (apenas|só|somente|simplesmente|meramente)\b|\bnão só\b[^.]{0,60}\b(mas|como) também\b", "paralelismo negativo: dizer Y diretamente"),
    (MED, r"\bsem [\wÀ-ÿ]+\.\s+sem [\wÀ-ÿ]+\.\s+(apenas|só|somente)\b", "tríade de fragmentos"),
    (MED, r"(^|[.!?]\s+)(o|a) (resultado|segredo|verdade|lição|solução|melhor parte)\s?\?", "pergunta-revelação"),
    (MED, r"\b(num mundo (cada vez mais|em constante)|nos dias de hoje|na era digital|no mundo atual)\b", "abertura oca"),
    (MED, r"\b(é (importante|essencial|fundamental|crucial) (salientar|referir|notar|destacar|realçar)|vale a pena (referir|destacar|notar)|importa (destacar|salientar|referir))\b", "importância anunciada"),
    (MED, r"\b(em suma|em conclusão|concluindo|para concluir)\b", "fecho-resumo"),
    (MED, r"\bquer (seja|sejas|esteja|tenha) .{1,50} ou\b", "leitor universal: escolher um segmento"),
    (MED, r"\b(desempenha\w* um papel|testemunho d[aeo]|faz toda a diferença|mergulh(e|ar|amos) (no|na|em))\b", "fórmula inflacionada"),
    (MED, r"\b(desbloque\w+|elev(e|ar|amos)|alavanc\w+|potenci(e|ar|amos)|revolucion\w+|impulsion\w+) (o|a|os|as) (seu|sua|seus|suas|teu|tua|vosso|vossa)\b", "verbo de hype"),
    (MED, r"\b(de excelência|soluções à medida|vasta gama|companheiros? de quatro patas|amigos? de quatro patas)\b", "fórmula de brochura"),
    (MED, r",\s+(garantindo|assegurando|proporcionando|oferecendo|permitindo|promovendo|contribuindo)\b", "cauda em gerúndio: outra frase, com um facto"),
    (MED, r"\b(temos o (prazer|orgulho) de|é com (enorme|grande|muito) (prazer|entusiasmo|orgulho))\b", "entusiasmo fabricado"),
    (MED, r"\b(especialistas afirmam|estudos (mostram|indicam|comprovam))\b", "atribuição vaga: fonte e ano"),
    (MED, r"\baté \d+ ?%", "falsa precisão: base, período e fonte"),
    (MED, r"\bnão hesite\b", "fecho genérico: dar a ação concreta"),
    # Brazilian leakage
    (HIGH, r"\b(celular(es)?|ônibus|aplicativos?|usuári[oa]s?|equipes?|contatos?|contatar|registrar|registre|registrou|banheiros?|café da manhã|deletar|tosas?|cadastr\w+|econômic\w+|eletrônic\w+|acadêmic\w+|higiênic\w+|telefônic\w+|anônim\w+|gêneros?|fenômenos?|bebês?|antônio)\b", "forma brasileira: usar a forma de Portugal"),
    (HIGH, r"\b(estou|está|estás|estamos|estão|estava|estavam|estar|continua|continuam) (se |me |te )?(?!quando\b)[\wÀ-ÿ]+(ando|endo|indo)\b", "gerúndio brasileiro: estar a + infinitivo"),
    (MED, r"(^|[.!?]\s+)(me|te|lhe|lhes) [\wÀ-ÿ]+", "próclise no início: usar ênclise (Envie-me)"),
    (MED, r"\b(nós|a gente) (te|lhe|lhes) [\wÀ-ÿ]+", "próclise brasileira: usar ênclise"),
    (MED, r"\b(telas?|fatos?|filhotes?|arquivos?|trem|parcelar|parcelas)\b", "possível forma brasileira: ecrã, facto, cria, ficheiro, comboio, prestações"),
    (MED, r"\bvocê\b", "evitar «você» em Portugal: omitir o pronome"),
    # calques
    (MED, r"\b(endereç(ar|amos|a) (um|o|os|este|esse) (problema|desafio|quest)|impact(ar|a|am|ou|ando)\b|aplicar para|no final do dia|performar|customiz\w+)", "calque do inglês"),
    (LOW, r"\b(eventualmente|definitivamente|suporta[rm]?)\b", "verificar falso amigo"),
    # words
    (LOW, r"\b(crucia(l|is)|fundamenta(l|is)|essencia(l|is)|imprescindíve(l|is)|inovador(a|es|as)?|diferenciad[oa]s?|além disso|por outro lado|nesse sentido|desta forma|jornada|descubra|saiba mais|robust[oa]s?|carinho e dedicação)\b", "tique frequente: julgar pela densidade"),
    (LOW, r"\b(acç\w+|direcç\w+|óptim\w+|recepç\w+|actua\w+)\b", "grafia anterior ao Acordo: manter só se for a do cliente"),
]


def portuguese_typo(lines):
    hits = []
    months = r"(Janeiro|Fevereiro|Março|Abril|Maio|Junho|Julho|Agosto|Setembro|Outubro|Novembro|Dezembro)"
    for i, line in enumerate(lines, 1):
        if re.match(r"^\s*(https?://|<|```)", line):
            continue
        for m in re.finditer(r"[\wÀ-ÿ»][   ][:;!?]", line):
            hits.append((MED, i, m.group(0), "tipografia: sem espaço antes de : ; ! ?"))
        for m in re.finditer(r"«[   ]|[   ]»", line):
            hits.append((LOW, i, m.group(0), "tipografia: aspas angulares sem espaço interior"))
        for m in re.finditer(r"[$€]\s?\d|\d\.\d{1,2}\s?(€|euros?)", line):
            hits.append((MED, i, m.group(0), "tipografia: 4,50 € (vírgula, símbolo depois)"))
        for m in re.finditer(r"\d\s?(AM|PM|am|pm)\b", line):
            hits.append((MED, i, m.group(0), "relógio de 24 horas"))
        for m in re.finditer(r"\bde " + months + r"\b", line):
            hits.append((MED, i, m.group(0), "mês em minúscula"))
        words = re.findall(r"[A-Za-zÀ-ÿ']+", line)
        long_words = [w for w in words if len(w) > 3]
        if 3 <= len(words) <= 14 and len(long_words) >= 3 and not line.rstrip().endswith((".", ",")):
            if sum(w[0].isupper() for w in long_words) / len(long_words) >= 0.75:
                hits.append((MED, i, line.strip()[:60], "Title Case: só a primeira palavra em maiúscula"))
    return hits


def portuguese_address(text):
    def n(p):
        return len(re.findall(r"(?<![\wÀ-ÿ])(%s)(?![\wÀ-ÿ])" % p, text, re.I))
    tu, formal, plural = n("tu|teus?|tuas?|contigo|ti"), n("você|consigo|o senhor|a senhora"), n("vocês|vossos?|vossas?|convosco")
    seu = n("seus?|suas?")
    out = []
    if tu and (formal or plural):
        out.append((HIGH, 0, "tu=%d / outras=%d" % (tu, formal + plural), "mistura de tratamento: escolher uma forma"))
    elif tu and seu:
        out.append((MED, 0, "tu=%d / seu=%d" % (tu, seu), "possível mistura tu/seu (seu pode ser «dele»)"))
    if formal and plural:
        out.append((MED, 0, "singular=%d / plural=%d" % (formal, plural), "mistura você/consigo com vocês/vosso"))
    return out


def detect_lang(text):
    def n(p):
        return len(re.findall(r"\b(%s)\b" % p, text, re.I))
    fr = n("le|la|les|des|une|vous|nous|est|pour|avec|dans|que")
    en = n("the|and|you|your|with|for|that|this|is|are")
    pt = n("o|os|as|um|uma|não|com|para|do|da|dos|das|em|no|na|são|que|é")
    if pt > fr and pt > en:
        return "pt"
    return "fr" if fr > en else "en"


def scan_patterns(lines, rules, flags=re.I | re.M):
    hits = []
    for sev, pat, msg in rules:
        rx = re.compile(pat, flags)
        for i, line in enumerate(lines, 1):
            for m in rx.finditer(line):
                hits.append((sev, i, m.group(0).strip(), msg))
    return hits


def french_typo(lines):
    hits = []
    for i, line in enumerate(lines, 1):
        if re.match(r"^\s*(https?://|<|```)", line):
            continue
        # missing (non-breaking) space before : ; ! ?  (skip URLs and times)
        for m in re.finditer(r"([\wÀ-ÿ»)\"'])([:;!?])(?!//|\d)", line):
            hits.append((MED, i, m.group(0), "typo : espace insécable manquante avant « %s » (norme France ; l'OQLF n'en exige que devant « : »)" % m.group(2)))
        # regular space instead of non-breaking (informational)
        for m in re.finditer(r"[\wÀ-ÿ] ([:;!?])", line):
            hits.append((LOW, i, m.group(0), "typo : espace ordinaire avant « %s », utiliser U+00A0 pour éviter le retour à la ligne" % m.group(1)))
        for m in re.finditer(r"\"[^\"]{1,80}\"|“[^”]{1,80}”", line):
            hits.append((MED, i, m.group(0), "typo : guillemets anglais, utiliser « » avec espaces insécables"))
        for m in re.finditer(r"\d%", line):
            hits.append((MED, i, m.group(0), "typo : espace insécable avant % (« 20 % »)"))
        for m in re.finditer(r"[$€]\s?\d|\d\.\d+\s?(€|%|euros?)", line):
            hits.append((LOW, i, m.group(0), "typo : format anglais (devise avant le nombre ou point décimal)"))
        for m in re.finditer(r"(?<=[a-zà-ÿ,] )" + MONTHS_DAYS + r"\b", line):
            hits.append((MED, i, m.group(0), "majuscule à un jour/mois en milieu de phrase"))
        for m in (re.finditer(r"(?<=[a-zà-ÿ,] )(Vous|Votre|Vos)\b", line) if "." in line else []):
            hits.append((LOW, i, m.group(0), "« Vous » en majuscule en milieu de phrase (sauf charte maison)"))
        words = re.findall(r"[A-Za-zÀ-ÿ']+", line)
        long_words = [w for w in words if len(w) > 3]
        if 3 <= len(words) <= 14 and len(long_words) >= 3 and not line.rstrip().endswith((".", ",")):
            caps = sum(1 for w in long_words if w[0].isupper())
            if caps / len(long_words) >= 0.75:
                hits.append((MED, i, line.strip()[:60], "Title Case dans un titre français : majuscule au premier mot seulement"))
    return hits


def english_title_case(lines):
    hits = []
    for i, line in enumerate(lines, 1):
        words = re.findall(r"[A-Za-z']+", line)
        long_words = [w for w in words if len(w) > 3]
        if 3 <= len(words) <= 12 and len(long_words) >= 3 and not line.rstrip().endswith((".", ",")):
            caps = sum(1 for w in long_words if w[0].isupper())
            if caps / len(long_words) >= 0.9:
                hits.append((LOW, i, line.strip()[:60], "Title Case headline: weak tell, fine if house style"))
    return hits


def tu_vous(text):
    tu = len(re.findall(r"(?<![\wÀ-ÿ])(tu|ton|ta|tes|toi|t')(?![\wÀ-ÿ])", text, re.I))
    vous = len(re.findall(r"(?<![\wÀ-ÿ])(vous|votre|vos)(?![\wÀ-ÿ])", text, re.I))
    if tu and vous:
        return [(HIGH, 0, "tu=%d / vous=%d" % (tu, vous), "mélange tu/vous dans un même texte : choisir une forme")]
    return []


def rhythm(text):
    sents = [s for s in re.split(r"(?<=[.!?])\s+", text) if len(s.split()) >= 3]
    if len(sents) < 8:
        return []
    lens = [len(s.split()) for s in sents]
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    out = []
    if cv < 0.35:
        out.append((MED, 0, "mean %.0f words, CV %.2f" % (mean, cv), "uniform sentence length (low burstiness): mix short and long sentences"))
    short = sum(1 for n in lens if n <= 5)
    if short / len(lens) > 0.4:
        out.append((MED, 0, "%d/%d sentences of 5 words or fewer" % (short, len(lens)), "staccato rhythm: too many punchy fragments"))
    return out


def endings(lines):
    """Flag a short aphoristic last line (kicker / moral ending)."""
    body = [l.strip() for l in lines if l.strip()]
    if len(body) < 4:
        return []
    last = body[-1]
    numberish = re.search(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|twelve|hundred|un|une|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|cent|dois|duas|três|quatro|seis|sete|oito|nove|dez)\b", last, re.I)
    if len(last.split()) <= 14 and not numberish and re.search(r"[.!]$", last):
        return [(LOW, len(lines), last[:70], "possible kicker/moral ending with no fact: end on a specific or a concrete next step")]
    return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--lang", default="auto", choices=["auto", "en", "fr", "pt"])
    a = ap.parse_args()
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    lang = detect_lang(text) if a.lang == "auto" else a.lang
    lines = text.splitlines()

    hits = scan_patterns(lines, SHARED, re.M)
    if lang == "en":
        hits += scan_patterns(lines, EN) + english_title_case(lines)
    elif lang == "pt":
        hits += scan_patterns(lines, PT) + portuguese_typo(lines) + portuguese_address(text)
    else:
        hits += scan_patterns(lines, FR) + french_typo(lines) + tu_vous(text)
    hits += rhythm(text) + endings(lines)

    words = max(len(text.split()), 1)
    order = {HIGH: 0, MED: 1, LOW: 2}
    hits.sort(key=lambda h: (order[h[0]], h[1]))
    counts = {s: sum(1 for h in hits if h[0] == s) for s in (HIGH, MED, LOW)}
    print("lang=%s words=%d HIGH=%d MED=%d LOW=%d  (MED per 100 words: %.1f)" % (
        lang, words, counts[HIGH], counts[MED], counts[LOW], 100 * counts[MED] / words))
    for sev, ln, snip, msg in hits:
        loc = "L%d" % ln if ln else "doc"
        print("%-4s %-5s %-40s %s" % (sev, loc, repr(snip)[:40], msg))
    if not hits:
        print("No pattern hits. Still check substance: every claim needs a number, name, date or place.")


if __name__ == "__main__":
    main()
