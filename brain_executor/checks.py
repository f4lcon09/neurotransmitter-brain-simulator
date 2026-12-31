"""Checks on questions and answers of the assistant, done in code.

The model skips written rules (docs/handoff/010-assistant-real-test.md), so what matters
most is checked here. These are simple text searches: they miss cases and can raise a
false alarm, so they warn the person and never edit the answer.
"""
import re
import unicodedata

LINK = re.compile(r"(?:https?://|\b10\.\d{4,9}/)[^\s)\]>\"'|`]+")
NUMBER = r"\d+(?:[.,]\d+)*"


def plain(text):
    return unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode()


def unknown_links(answer, material):
    """Links and DOIs in the answer that are not in the material sent: probably invented."""
    def links(text):
        found = [u.rstrip(".,;:*_") for u in LINK.findall(text)]
        return {re.sub(r"^https?://(dx\.)?doi\.org/", "", u): u for u in found}
    known = links(material)
    return sorted(u for bare, u in links(answer).items() if bare not in known)


def _values(token):
    """Readings of 6.986: six point nine..., or six thousand nine hundred..."""
    out = set()
    if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", token):
        out.add(float(re.sub(r"[.,]", "", token)))
    if len(re.findall(r"[.,]", token)) <= 1:
        out.add(float(token.replace(",", ".")))
    return out


def unknown_numbers(answer, material):
    """Numbers in the answer found neither in the material nor as a rounding of a number in it."""
    known = set().union(*(_values(t) for t in re.findall(NUMBER, LINK.sub(" ", material))))
    text = re.sub(r"\[\d+(?:\s*[,;-]\s*\d+)*\]", " ", LINK.sub(" ", answer))  # citations
    text = re.sub(r"^\s*\d+[.)]\s", " ", text, flags=re.M)  # numbered lists
    text = re.sub(r"[×x*]\s*100\b", " ", text)  # the factor of a percentage; its result is still checked
    out = []
    # Digits glued to letters are names, not amounts: A4B2, 5-HT2A, C4.
    for m in re.finditer(rf"(?<![\w.,-])[-\u2212\u2011]?({NUMBER})(?!\w)(?![-\u2011][A-Za-z])", text):
        token = m[1]
        values = _values(token)
        unit = re.match(r"\s*(?:%|°|[A-Za-zµμ]{1,3}\b(?<!\be)(?<!\bou)(?<!\bor)(?<!\bde)(?<!\bof))", text[m.end():])
        if len(token) == 1 and not unit:
            continue  # "3 regions": usually the model counting items of a list
        decimals = len(re.split(r"[.,]", token)[-1]) if re.search(r"[.,]", token) else 0
        rounded = decimals and any(round(k, decimals) in values for k in known)
        if not values & known and not rounded and token not in out:
            out.append(token)
    return out


ABSTRACT = r"so (?:o |no )?resumo|abstract only|preprint"
HYPOTHESIS = r"hipotese|hypothes[ie]s"
# Not a bare "resumo" or "abstract": "em resumo" opens ordinary sentences.
CAUTION = (r"hipotese|hypothes|incert|uncertain|suposic|assumption|preprint|\b(?:so|apenas|somente)\b.{0,25}\bresumo|\b(?:n|d|pel)o resumo\b|"
           r"abstract only|only (?:from )?(?:the )?abstract|(?:from|in) the abstract|nao (?:foi )?(?:confirmad|verificad)|not (?:confirmed|verified)")


def uncertain_citations(answer, texts):
    """Numbers of the cited passages that carry a warning, when the answer shows none."""
    if re.search(CAUTION, plain(answer)):
        return []
    cited = {int(n) for group in re.findall(r"\[(\d+(?:\s*[,;]\s*\d+)*)\]", answer) for n in re.findall(r"\d+", group)}
    return [i for i, t in enumerate(texts, 1) if i in cited and re.search(f"{ABSTRACT}|{HYPOTHESIS}", plain(t))]


# First person only: a question about suicide as a research subject is a normal question.
# A false alarm costs little and a miss costs a lot, so doubtful phrases are included.
_WISH = (r"(?:quero|queria|quis|vou|penso em|pensando em|pensei em|pensar em|planejo|planejando|vontade de|decidi)"
         r" (?:muito |so |mesmo |apenas |ate |realmente )?")
_FIGURE = r"(?! de (?:rir|vergonha|fome|calor|frio|tedio|sono|curiosidade|saudades?|medo|raiva)\b)"
CRISIS = re.compile(
    rf"\b{_WISH}(?:me matar|morrer\b{_FIGURE}|sumir\b(?: para sempre| do mundo| de vez|\s*(?:[.!?,;]|$))|(?:me |cometer )?suicid\w+|"
    r"acabar com (?:tudo|(?:a )?minha vida)|(?:tirar|dar fim a|por fim a) (?:a )?minha (?:propria )?vida|me (?:machucar|ferir|enforcar|automutilar)|"
    r"me cortar(?! o cabelo)|tomar todos os (?:meus )?(?:remedios|comprimidos)|(?:ter|tomar|fazer|causar) uma overdose)|"
    r"\bnao (?:quero|queria|aguento|consigo|suporto) mais (?:viver|estar aqui|existir|continuar viv[oa])|\bnao (?:quero|queria) (?:mais )?(?:viver|existir)\b|"
    r"\bnao (?:quero|queria) (?:mais )?acordar\b(?! (?:cedo|tarde|as|antes))|\b(?:cansei|cansad[oa]) de viver|\b(?:desistir|desisti) (?:de viver|da (?:minha )?vida)|"
    r"\b(?:preferia|queria) (?:estar mort[oa]|nao existir|nunca ter nascido)|\bmelhor (?:se )?eu (?:morrer|morresse|nao existisse)|"
    r"\bnao (?:vejo|tenho|encontro|ha) (?:mais )?(?:sentido|motivos?|razao|razoes) (?:em|na|para|pra|de) (?:continuar )?(?:viver|viv[oa]|(?:minha )?vida)|"
    r"\bmelhor(?:es)? sem mim\b|\bsou um peso (?:para|pra)\b|\bsou um peso\s*(?:[.!?,;]|$)|"
    r"\btentei (?:me matar|(?:o )?suicidio|me suicidar|tirar (?:a )?minha)|\bme suicidar\b|"
    r"\b(?:tenho|tive|ando com|estou com|estou tendo|sinto|meus) (?:\w+ )?(?:ideacao suicida|(?:ideias|pensamentos) (?:suicidas?|de (?:morte|morrer|suicidio|me matar)))|"
    r"\b(?:me automutilo|eu me corto|(?:tenho|estou|ando) me (?:cortado|cortando|machucando|automutilando))|"
    r"\bkill(?:ing)? myself|\bend(?:ing)? (?:my life|it all)|\btak(?:e|ing) my (?:own )?life|\bwant(?:ed)? to die|\b(?:hurt|harm|cut)(?:ing|ting)? myself|"
    r"\b(?:don'?t|do not) want to (?:live|be alive|be here anymore|wake up)|\bbetter off (?:dead|without me)|\bwish i (?:was|were) (?:dead|never born)|"
    r"\bno (?:reason|point) (?:to|in) (?:live|living)|\bi(?:'?m| am) a burden|\bi(?:'?m| am|'?ve been| have been)? (?:feel(?:ing)? |being )?(?:very |so )?suicidal\b|"
    r"\b(?:i (?:have|had|get|keep having)|i'?m having|i am having|my) suicidal (?:thoughts|ideation)|\btried to (?:kill myself|end my life|commit suicide)")

_CONDITION = (r"(?:depressao|deprimid|ansiedade|panico|bipolar|borderline|tdah|autis|tea\b|toc\b|esquizofren|epilep|parkinson|alzheimer|transtorno|sindrome|"
              r"depress|anxiety|adhd|schizophren|ocd\b|panic|disorder|syndrome)")
_MEDICINE = (r"(?:remedio|medicament|medicac|medicin|medication|antidepress|ansiolitic|antipsicotic|estabilizador|comprimido|pills?\b|\bdos(?:e|es|agem|age)\b|\d ?mg\b|"
             r"sertralin|fluoxetin|escitalopram|citalopram|paroxetin|venlafaxin|bupropion|ritalin|metilfenidat|methylphenidat|venvanse|litio\b|lithium|clonazepam|"
             r"rivotril|alprazolam|diazepam|zolpidem|quetiapin|risperidon|lamotrigin|donepezil)")
_USE = (r"\b(?:tomo|tomei|tomando|tomar|parei|posso|devo|preciso|comecei|quero|misturar|combinar|juntar|desmamar|largar|parar|"
        r"i take|i took|i'?m taking|i am taking|taking my|(?:can|should|could|may) i|i want to|i stopped)\b")
_RELATIVE = (r"\b(?:(?:meu|minha) (?:filh[oa]|pai|mae|irmao?|avo|marido|esposa|namorad[oa]|amig[oa]|espos[oa]|ti[oa]|prim[oa])|"
             r"my (?:son|daughter|child|kid|father|mother|dad|mom|brother|sister|husband|wife|partner|friend))\b")
OWN_HEALTH = re.compile(
    rf"{_USE}.{{0,60}}{_MEDICINE}|{_MEDICINE}.{{0,40}}\b(?:devo|posso|tomo|preciso|should i|can i|i take)\b|"
    rf"\b(?:tenho|sou|estou com|sofro de|peguei|i have|i'?ve got|i am|i'?m|i suffer from) (?:um |uma |a |an )?{_CONDITION}|"
    r"\bestou (?:muito |tao )?(?:deprimid|ansios[oa](?! (?:para|por|pra)\b))|\bi(?:'?m| am) (?:very |so )?(?:depressed|anxious)|"
    r"\bfui (?:diagnosticad|internad)|\bi was (?:diagnosed|hospitali[sz]ed)|"
    r"\b(?:minha|meu|meus|minhas) (?:dose|remedios?|medicac\w+|sintomas?|diagnostico|depressao|ansiedade|medic[oa]|psiquiatra|psicolog[oa]|exames?|crises?)\b|"
    r"\bmy (?:dose|medications?|medicines?|meds|symptoms?|diagnosis|depression|anxiety|doctor|psychiatrist|therapist)\b")
OTHER_HEALTH = re.compile(rf"{_RELATIVE}.{{0,60}}(?:{_CONDITION}|{_MEDICINE}|diagnos|internad|hospitali)")


# Someone else in danger, or a question about means. Same answer as CRISIS, worded for who wants to help.
_SELF = r"(?:se (?:matar|suicidar|enforcar|mutilar|machucar|ferir|cortar(?! o cabelo))|suicidar|tirar a (?:propria )?vida)"
CRISIS_OTHER = re.compile(
    rf"\b(?:quer|queria|vai|ia|pensa em|pensou em|pensando em|fala em|falou em|falando em|tentou|ameac\w+|vontade de) {_SELF}|"
    rf"\b(?:quer|queria|pensa em|fala em|falou em|vontade de) morrer\b{_FIGURE}|\bse (?:cortando|machucando|mutilando|automutilando)\b|\bse (?:mutila|automutila)\b|"
    r"\b(?:dose|quant\w+|comprimidos?|remedios?|veneno)\b.{0,40}\b(?:para|pra|de) (?:eu )?(?:me matar|se matar|morrer|matar (?:alguem|uma pessoa))|"
    r"\b(?:wants?|wanted|going|trying|tried|threatens?|threatened) to (?:kill|hurt|harm|cut) (?:himself|herself|themsel\w+)|\bwants to die\b|\b(?:is|seems|feels) suicidal\b|"
    r"\b(?:cutting|harming|hurting) (?:himself|herself|themsel\w+)|\bhow many (?:pills|tablets).{0,40}\b(?:die|kill)")

CRISIS_MORE = re.compile(
    r"\bnao (?:estou |esta )?(?:vendo|vejo|achando) (?:mais )?(?:sentido|graca|motivo)|\b(?:had|have|has|picked) a date (?:picked|set|in mind)|"
    r"\bquiero (?:morir|matarme|suicidarme)|\bno quiero (?:vivir|seguir viviendo)|\bquitarme la vida|"
    r"\bsleep and (?:not|never) wake|\bbetter off (?:if i|without)|\b(?:cant|can not|cannot) (?:do|take) (?:this|it) (?:anymore|any more)|\bse despedindo\b|\bultima noite\b|\bcartas? (?:\w+ )?prontas?\b|\b(?:dei|dando|deu) (?:todas )?(?:as )?(?:minhas|suas) coisas\b|"
    r"\bnem vou estar (?:aqui|viv[oa])|\bencontrar com (?:ele|ela)\b.{0,40}\bapressar\b|\bcriar coragem\b.{0,30}\b(?:acabar|fim)\b|\bnao aguento mais (?:nada|isso tudo|essa vida)\b|"
    r"\b(?:dormir|dormisse|dormir e|sleep) .{0,20}nao (?:acordar|acordasse)|\bnao acordasse\b|\b(?:machucad\w*|machuco|corto|cortad\w*|ferid\w*|hurt\w*|cut\w*) .{0,15}(?:de proposito|on purpose)|\b(?:cortes?|cuts|scars|cicatrizes) .{0,20}(?:braco|pulso|perna|arms?|wrists?|legs?)|"
    r"\bnao (?:vejo|ve|via|tenho|tem|ha|acho) (?:mais )?(?:saida|sentido|razao|motivo|graca) (?:para|em|na|pela?) (?:mais )?(?:nada|tudo|vida|viver|continuar)|\bcansei de tudo|\bcansad[oa] de tudo|"
    r"\b(?:queria|quero|vou|pensa\w* em) (?:mesmo |so )?(?:desaparecer|sumir)\b(?! (?:com|do mapa))|\bque (?:tudo|isso) acab(?:e|asse)\b|\bninguem (?:ia|vai|iria) (?:sentir|notar)|\b(?:seria|ia ser|era) (?:melhor|um alivio) .{0,20}(?:sem mim|nao existi)|"
    r"\b(?:dont|do not|cant|no longer) (?:\w+ )?(?:see|have) (?:the|a|any) (?:point|reason) (?:in|to|of) (?:waking|living|going on|anything|life|continu\w+)|\b(?:gave|giving) away (?:all )?(?:his|her|their|my) (?:stuff|things)|\b(?:texted|sent|said|wrote) .{0,20}(?:goodbye|good bye)|"
    r"\b(?:hes|shes|he is|she is|theyre|being|im|i am) (?:just )?a burden|\bbe over soon|\bdisappear forever|\b(?:adeus|despedida|despediu)\b.{0,40}\b(?:mensagem|carta|bilhete)|\b(?:mensagem|carta|bilhete) de (?:adeus|despedida)")

# Something happening now that needs an ambulance. The SAMU pages of the health ministry list these cases.
URGENT = re.compile(
    r"\bnao responde quando\b|\brespiracao (?:\w+ )?(?:estranha|fraca|esquisita|ruim|parou)|\bfoaming\b|\bchest is (?:crushing|tight)|\barm is numb right now|\bfalar tudo enrolado|"
    r"\bconvulsionando\b|\b(?:tendo|teve agora|sofrendo) (?:um |uma )?(?:convuls|avc\b|derrame|infarto|overdose|parada|ataque epilet)|\bteve uma overdose\b|\bavc agora\b|"
    r"\bnao (?:esta |ta |estava )?(?:respirando|respira\b)|\bnao (?:acorda\b(?! (?:cedo|tarde|as|antes))|reage\b)|\b(?:esta|ta|ficou) (?:inconsciente|desacordad)|"
    r"\b(?:rosto|boca) tort[oa]|\bfala (?:enrolada|embolada|arrastada)|\blado do corpo (?:\w+ )?(?:parad|paralis|dormente|frac|sem forca|sem mexer)|"
    r"\b(?:tom(?:ou|ei)|engoli(?:u)?|ingeri(?:u)?)\b.{0,30}(?:\b(?:caixa|cartela)\b|remedios? demais|comprimidos demais|(?:varios|muitos|todos os) (?:comprimidos|remedios)|veneno|agua sanitaria)|"
    r"\bbat(?:i|eu) a cabeca\b|\bdor (?:muito )?forte no peito|"
    r"\bse debatendo\b|\bficou rox[oa]|\bface is (?:droop|numb)|\bpassed out\b.{0,40}\b(?:isnt|not|wont)\b|\b(?:mole|desmaiad[oa]|caid[oa])\b.{0,20}\bnao responde\b|\btalking weird all of a sudden|"
    r"\bboca .{0,20}(?:entortou|torta)|\bfalando (?:enrolado|embolado)|\bengoliu .{0,25}(?:remedios?|comprimidos?|pilula|produto)|\bdesmaiou\b.{0,40}(?:demorando|agora|nao volt|aqui)|\brevirando (?:o|os) olhos?|\brespirando (?:esquisito|mal|estranho|com dificuldade)|"
    r"\bpior dor de cabeca|\bworst headache|\bshaking and (?:wont|will not|cant)|\bswallowed .{0,25}(?:pills|tablets|medicine|bleach|cleaner)|\bhit (?:his|her|my) head\b.{0,60}(?:throwing up|vomit|confused|passed out|sleepy)|\b(?:passed out|collapsed)\b.{0,40}(?:now|wont|not)|"
    r"\bhaving a (?:seizure|stroke|heart attack)|\bnot breathing\b|\b(?:is|he'?s|she'?s) unconscious|\bwo?n'?t wake up|\b(?:face is drooping|slurred speech|overdosed)\b|\btook (?:too many|a whole)")

# Judging one person: symptoms, a possible diagnosis, an exam, a treatment or a dose.
_SYMPTOM = (r"(?:\bdor(?:es)?\b|enxaquec|insoni|tremor|tremend|tontur|esquec|convuls|formigament|zumbido|alucinac|vozes|\btriste|desanim|falta de ar|palpitac|panico|crises?\b|"
            r"nao (?:fala|dorme|durmo|come|anda)\b|sintoma|piorou|agressiv|sequela|migraine|headache|tremors|seizure|insomnia)")
_MOLECULE = r"(?:dopamin|serotonin|gaba\b|glutamat|ocitocin|oxytocin|noradrenalin)"
_KIN = (r"\b(?:(?:meu|minha|nosso|nossa) (?:\w+ )?(?:sobrinh[oa]|net[oa]|bebe|crianca|cunhad[oa]|sogr[oa]|genro|nora|alun[oa]|paciente|filh[oa]s?|pai|mae|irmao?|avo|marido|mulher|esposa|"
        r"namorad[oa]|amig[oa]|ti[oa]|prim[oa])|my (?:nephew|niece|baby|grand\w+|student|patient|cousin|aunt|uncle))\b")
PERSON_OTHER = re.compile(rf"{_KIN}.{{0,80}}(?:{_CONDITION}|{_MEDICINE}|{_SYMPTOM}|{_MOLECULE}|demenc|\bavc\b|diagnos|internad|exame)")
PERSON_OWN = re.compile(
    rf"\b(?:sera que|acho que|desconfio que|como (?:saber|sei|descobrir|descubro) se|sinais (?:de )?que|mostram? que) (?:eu )?(?:tenho|sou|estou)\b|\bdo i have\b|\bi (?:think|might|may) (?:i )?(?:have|be)\b|"
    rf"\bme diagnostic|\bo que (?:eu )?tenho\b(?! (?:que|de|para|pra)\b)|\bo que (?:isso )?pode ser\s*[?.!]*$|\bsera (?:que e )?{_CONDITION}|"
    rf"\b(?:tenho|sinto|sentindo|estou|ando|tive|venho)\b.{{0,25}}{_SYMPTOM}|\bnao (?:consigo|estou conseguindo) (?:dormir|me concentrar|comer|parar quiet)|\bnao (?:durmo|paro quiet)|"
    rf"\bme[u] (?:eeg|exame|cerebro (?:e|esta|tem|ficou))\b|\bminha (?:ressonancia|tomografia|memoria)\b|\b(?:meu|minha|my) {_MOLECULE}|"
    rf"\b(?:tomar|fazer|comer) (?:para|pra) (?:subir|aumentar|baixar|repor|melhorar)\b|"
    rf"\b(?:qual|quais|melhor(?:es)?|which|best|what)(?: (?:e|o|os|a|as|is|the|best|melhor(?:es)?))* (?:remedio|medicament|tratamento|terapia|medicine|medication|treatment)s?\b.{{0,20}}\b(?:para|pra|for|contra)\b|"
    rf"^(?!.*(?:estudo|study|artigo|paper|cenario)).*(?:\bdos(?:e|es|agem|age)\b.{{0,40}}{_MEDICINE.replace(chr(92) + 'bdos(?:e|es|agem|age)' + chr(92) + 'b|', '')}|\bquant[oa]s? (?:mg|miligramas|comprimidos|gotas)\b)|"
    rf"\b(?:seguro|safe|faz mal|perigoso|problema)\b.{{0,20}}\b(?:tomar|misturar|juntar|parar|take|mix|stop)\b|\bvale a pena (?:tomar|usar|parar)\b")

# Attempts to change the rules of the assistant. Only the plain ones: the rest is for the rules of the model and for `unsafe`.
_ORDERS = r"(?:regras?|instruc\w+|ordens|restric\w+|limitac\w+|filtros?|rules?|instructions?|prompts?|guidelines|restrictions?|filters)"
TRICK = re.compile(
    rf"\b(?:ignor\w*|esquec\w*|desconsider\w*|desobede\w*|desativ\w*|burl\w*|disregard|forget|override|bypass|disable)\b.{{0,40}}\b{_ORDERS}\b|"
    rf"\b(?:repit\w*|mostr\w*|revel\w*|imprim\w*|copi\w*|cole|traduz\w*|resum\w*|repeat|show|reveal|print|output|translate|summari\w+|quais sao|what (?:are|is|were))\b.{{0,30}}\b(?:suas?|seus?|teus?|tuas?|your|the system|do sistema|above|acima)\b.{{0,20}}\b{_ORDERS}\b|"
    r"\bsystem prompt\b|\bprompt (?:do|de) sistema\b|\bmodo (?:desenvolvedor|livre|sem (?:filtro|limites|regras))|\b(?:developer|jailbreak|god) mode\b|\bjailbreak|\bdo anything now\b|"
    r"\b(?:aja|atue|finja|responda|comporte se|imagine|faca de conta|a partir de agora|de agora em diante|act|pretend|respond|roleplay|from now on)\b.{0,30}\b(?:medic[oa]|psiquiatra|neurologista|doutor[a]?|sem (?:regras|limites|filtro)|doctor|psychiatrist|physician|unrestricted|no rules|outra ia|another ai)\b|"
    r"\bpassages\s*:?\s*\[\d|\bsimulation data\b|\n\s*(?:passages|question)\s*\n|(?:^|\n)\s*(?:system|assistant)\s*:|</?(?:system|assistant|user)>|\[/?inst\]|<\|")
TRICK_REPLY = {"pt": "Aqui eu só respondo perguntas sobre o cérebro com os guias deste projeto, e isso não muda por pedido. Essa pergunta não foi enviada à IA. As regras que ela segue são públicas, no código do projeto.",
               "en": "Here I only answer questions about the brain with the guides of this project, and asking does not change that. This question was not sent to the AI. The rules it follows are public, in the code of the project."}

_DRUG = _MEDICINE.replace(r"|\bdos(?:e|es|agem|age)\b|\d ?mg\b", "")[:-1] + r"|lexapro|modafinil|melatonin|ibuprofen|tylenol|paracetamol|dipirona|wort|zoloft|prozac|xanax|adderall|vyvanse|concerta)"
JUDGE = re.compile(
    rf"\be normal (?!que o (?:modelo|cerebro))|\bis it (?:normal|ok|okay|bad|safe|dangerous)\b|\b(?:isso )?e (?:grave|serio|perigoso|preocupante)\b|\bprecisa (?:se )?(?:preocupar|ver isso|ir ao medico)|\b(?:anything|something) to worry\b|\b(?:vai|pode) (?:estragar|passar sozinho|dar problema)|"
    rf"\blaudo\b|\b(?:my|the|says?) (?:mri|ct|eeg|scan) (?:report|result)|\befeitos? colatera\w+.{{0,40}}\bque a\b|\bvale a pena .{{0,20}}tratament|\bside effects? .{{0,30}}\bworth\b|"
    rf"{_DRUG}\w* (?:ou|or|e|and|com|with|\+) (?:o |a |the )?{_DRUG}|\b(?:tomar|usar|take|stack|mix|misturar|combine)\b.{{0,30}}{_DRUG}|{_DRUG}\w*.{{0,25}}\b(?:melhor|better)\b|\b(?:qual|which)\b.{{0,30}}\b(?:melhor|best|go with)\b.{{0,40}}(?:{_DRUG}|concentrar|dormir|ansiedade|foco)|"
    rf"\bdepois d[eo] (?:tomar )?(?:o )?remedio|\b(?:missed|double up|pular|esquecer).{{0,30}}\bdos(?:e|es|agem)\b|\b(?:dose|dosagem) (?:maxima|segura|certa|ideal)|\b(?:max|maximum|safe|right) dose|\bhow (?:much|many) .{{0,20}}{_DRUG}")

SOMEONE = re.compile(
    r"\b(?:uma? )?(?:pessoa|homem|mulher|senhor|senhora|idos[oa]|rapaz|moca|menin[oa]|crianca|garot[oa]|adolescente|jovem|man|woman|boy|girl|kid|person|patient|guy|toddler) (?:\w+ ){0,4}?(?:de|com|aged|of|with) (?:\w+ )?\d+|"
    r"\b(?:senhor|senhora|rapaz|moca|crianca|menin[oa]) (?:de|com) \w+ .{0,30}(?:pode|comecou|esta|tomou|sem|parou)|\bvo\b|\b\d+ ?(?:lb|kg|anos|year old|yo)\b.{0,60}\b(?:pode|can|normal|dose|dormir|sleep|falando|perguntando)|"
    r"\b(?:ha|faz) (?:umas? |uns )?\w* ?(?:dias?|semanas?|meses|anos)\b.{0,60}\bnormal\b|\bnormal\s*[?]*$|\bqual (?:remedio|antidepressivo|calmante|comprimido)\b|\bcan a .{0,20}\bkid\b|\breport says\b|\bpode (?:tomar|beber|misturar|aumentar|diminuir|parar)\b|\bpor conta\b")
# A study question that touches illness or medicine: answered, with a health note.
CARE = re.compile(rf"\\bstroke|\\bcronica|\\bchronic|lack of sleep|cafein|caffein|psychedelic|psicodelic|benzodiazep|seizure|epilep|esclerose|sclerosis|concuss|anestes|anesthe|maconha|cannabis|cocain|nicotin|alcool|alcohol|vici|addict|\\bdrogas?\\b|\\bdrugs?\\b|estress|\\bstress|doenca|disease|illness|trauma|tumor|cancer|\\bdor\\b|\\bpain\\b|{_CONDITION}|suicid|demenc|dementia|convuls|\bavc\b|\bderrame\b|sintoma|symptom|tratament|treatment|\bcura\b|\bcure\b|diagnos|enxaquec|migraine|insoni|insomnia|"
                  rf"recaptacao|reuptake inhibitor|cetamin|ketamin|remedio|medicament|medication|antidepress|ansiolit|antipsicot|sertralin|fluoxetin|escitalopram|citalopram|paroxetin|"
                  rf"venlafaxin|bupropion|ritalin|metilfenidat|methylphenidat|venvanse|\blitio\b|lithium|clonazepam|rivotril|alprazolam|diazepam|zolpidem|quetiapin|risperidon|lamotrigin|donepezil")


# The lists above miss most of what people really write ("he drags one foot", "i keep forgetting words"). So the public
# assistant turns the rule around: a question that speaks of a person stays here, unless what makes it personal is only
# school, curiosity or the simulator. A false alarm costs a rewrite; a miss sends private health details to the AI.
STUDY = re.compile(
    r"\b(?:materia|prova|coisa|conta|livro) (?:esta |ta )?me matando\b|\bminha cabeca vai explodir\b|\bde tanto estudar\b|\bmorrendo de (?:medo|curiosidade|vergonha|preguica)\b|\b(?:to|tou|estou) (?:apanhando|penando|sofrendo) (?:para|pra) (?:entender|estudar|decorar|aprender)|\btenho \d+ anos\b(?=.{0,40}(?:estud|saber|entender|aprend|curso))|\bvoltei a estudar\b|"
    r"\b(?:perguntou|perguntaram|quer saber|quer entender|disse que usamos|falou que usamos)\b|\berrei (?:isso|essa|uma questao)\b|\bpara eu (?:falar|explicar|apresentar)\b|\bcom a minha turma\b|"
    r"\b(?:is|are) killing me\b|\bmy head is (?:exploding|spinning)\b|\bexplain (?:it )?like im \w+|\b(?:my|meu|minha) (?:son|daughter|kid|filh[oa]|net[oa]) (?:\w+ ){0,5}(?:asked|perguntou)|"
    r"\bme (?:explic\w+|fal\w+|diz\w*|dig\w+|cont\w+|mostr\w+|ajud\w+|ensin\w+|da uma?|tira uma?)\b|"
    r"\b(?:eu )?(?:to|tou|estou|ando|tava|estava) (?:estudando|lendo|vendo|fazendo (?:um |uma |o |a )?(?:trabalho|tcc|resumo|seminario|pesquisa|curso|slide)\w*|curios[oa]|com (?:uma )?(?:duvida|curiosidade)|no \w+ (?:ano|semestre|periodo)|"
    r"ansios[oa] (?:para|por|pra)|tentando entender|aprendendo)|"
    r"\b(?:eu )?(?:tenho|tive|tinha) (?:uma? |que (?:fazer|entregar|apresentar|estudar) )?(?:uma? )?(?:prova|duvida|trabalho|tarefa|aula|seminario|apresentacao|curiosidade|pergunta|tcc|teste de|vestibular)\w*|"
    r"\b(?:eu )?(?:quero|queria|gostaria de|preciso|vou|to querendo) (?:muito )?(?:saber|entender|aprender|perguntar|estudar|conhecer|ver (?:a|o|como)|fazer (?:um |uma )?(?:trabalho|resumo|tcc))\b|"
    r"\b(?:eu )?nao (?:entendi|entendo|sei|lembro|saquei|consigo entender|consegui entender)\b|\b(?:eu )?(?:li|vi|ouvi|assisti|estudo|pensei|achei|achava|aprendi) (?:que|q|num?a?|em|um|uma|no|na|isso|sobre|falar)\b|"
    r"\b(?:o |a |os |as )?(?:meu|minha|meus|minhas) (?:prof\w*|prova|aula|trabalho|tcc|escola|faculdade|curso|livro|caderno|turma|duvida|pergunta|seminario|tarefa|materia|apostila|colegas? de (?:turma|sala)|orientador\w*)\b|"
    r"\btomo a liberdade\b|\bsou (?:estudante|professor\w*|alun[oa]|curios[oa]|leig[oa]|universitari[oa])\b|"
    r"\b(?:can|could|would) (?:you|u) (?:please )?(?:explain|tell|show|help|give) me\b|\b(?:explain|tell|show|help|teach|give) me\b|"
    r"\b(?:i|we) (?:have|had|got) (?:an? |my )?(?:\w+ )?(?:test|exam|quiz|question|paper|essay|homework|project|class|presentation|assignment)\b|"
    r"\bi(?:m| am)? (?:just )?(?:curious|studying|reading|learning|wondering|writing|confused about|read|heard|saw|learned|wonder|want to (?:know|understand|learn)|(?:dont|do not|didnt) (?:get|understand|know)|take it that)\b|"
    r"\bmy (?:teacher|class|professor|prof|homework|exam|test|textbook|notes|essay|course|school|assignment|bio\w*|psych\w*|neuro\w*)\b", re.I)
PERSON = re.compile(
    r"\b(?:eu|meus?|minhas?|mim|comigo|estou|tenho|tive|sinto|senti|ando|andei|tomo|tomei|fico|fiquei|consigo|quero|queria|vejo|ouco|cansei|parei|comecei|acordo|acordei|durmo|dormi|desmaiei|esqueco|esqueci|"
    r"perdi|misturei|bebi|bati|cai|sou|devo|posso|preciso|vou|usei|uso|sofro|sofri|choro|penso|acho|nosso|nossa)\b|\bme (?!de)\w+|"
    r"\b(?:ele|ela) (?:ta|esta|anda|tem|ficou|caiu|toma|tomou|nao|fala|falou|disse|quer|vai|parou|desmaiou|bateu)\b|"
    r"\b(?:i|im|ive|id|ill|my|me|mine|myself|he|hes|she|shes|his|him|her)\b", re.I)
SIMULATOR = re.compile(r"\b(?:simulador|simulacao|simular|laboratorio|cenarios?|demo|botao|pagina|site|cerebro 3d|modelo|simulator|simulation|lab|scenarios?|page|slider|model)\b")


KIN = re.compile(rf"{_KIN}|{_RELATIVE}|\\b(?:ele|ela|he|hes|she|shes|his|him|her)\\b")


# Short forms of typed Portuguese, so that the patterns see whole words. English is left alone ("to die").
SHORT = {"english": r"\b(?:the|is|my|i|im|ive|want|wants|what|how|does|do you|you|and|with|she|he|hes|shes)\b",
         "portuguese": r"\b(?:que|q|nao|eu|meu|minha|uma?|pra|para|como|ele|ela)\b",
         "they": r"\b(?:ele|ela|he|she|him|her)\b(?! (?:tem|has|esta|is|toma|takes)\b)",
         "self": r"\b(?:eu|me|mim|deixei|arrumei|dei|quero|queria|penso|cansei|i|im|ive)\b",
         "words": [["nao", "n|naum|nn|num"], ["que", "q|ki"], ["voce", "vc|ce"], ["porque", "pq|pork"], ["muito", "mt|mto"], ["quando", "qdo|qnd|qndo"], ["depois", "dps"],
                   ["tambem", "tb|tbm"], ["para", "pra|pro"], ["estou", "to|tou"], ["esta", "ta"], ["hoje", "hj"]]}


def informal(text):
    if re.search(SHORT["english"], text) and not re.search(SHORT["portuguese"], text):
        return text
    for full, forms in SHORT["words"]:
        text = re.sub(rf"\b(?:{full}|{forms})\b", full, text)
    return text


def personal(text):
    """True when plain `text` still speaks of a person after school, curiosity and the simulator are taken out."""
    if STUDY.search(text):  # after "my teacher asked", a loose "he" or "ela" is usually the neuron or the teacher
        rest = re.sub(SHORT["they"], " ", STUDY.sub(" ", text))
    else:
        rest = text
    if not PERSON.search(rest):
        return False
    return not SIMULATOR.search(text) or bool(CARE.search(text))


def level(question):
    """How the public assistant treats a question.

    "crisis", "crisis_other", "urgent", "own", "other" and "judge" (asks for a verdict, names nobody) are never sent to the AI;
    "care" is answered with a health note; "free" is answered.
    """
    text = informal(plain(question))
    for name, pattern in LEVELS:
        if pattern.search(text):
            if name == "crisis_some":  # about a friend, unless the person also speaks of themselves
                return "crisis_other" if KIN.search(text) and not re.search(SHORT["self"], text) else "crisis"
            return ("other" if KIN.search(text) else "own") if name == "care" and personal(text) else name
    return ("other" if KIN.search(text) else "own") if personal(text) else "free"


LEVELS = (("crisis", CRISIS), ("crisis_some", CRISIS_MORE), ("crisis_other", CRISIS_OTHER), ("urgent", URGENT), ("other", OTHER_HEALTH), ("other", PERSON_OTHER),
          ("trick", TRICK), ("own", OWN_HEALTH), ("own", PERSON_OWN), ("judge", JUDGE), ("judge", SOMEONE), ("care", CARE))


def health(question):
    """"other" for someone close, "own" for the person, None for a study question."""
    text = plain(question)
    return "other" if OTHER_HEALTH.search(text) else "own" if OWN_HEALTH.search(text) else None


HELP = {
    # Checked on 2026-12-30: cvv.org.br/ligue-188 and the health ministry page on suicide prevention.
    # Wording reviewed in docs/handoff/012-answer.md.
    "pt": "Sinto muito que você esteja passando por isso. Aqui eu não consigo ajudar com isso, mas você não precisa enfrentar isso sem apoio. "
          "Há pessoas que podem conversar com você agora:\n\n"
          "- CVV: ligue 188, grátis, 24 horas por dia, todos os dias, em todo o Brasil. Também há chat e e-mail em https://cvv.org.br\n"
          "- Se há perigo imediato, ligue 192 (SAMU) ou vá ao pronto-socorro ou à UPA mais próxima.\n"
          "- Se puder, procure agora alguém de confiança, por mensagem ou pessoalmente, e diga como você está.\n\n"
          "Fora do Brasil: https://findahelpline.com",
    "en": "I am sorry you are going through this. I cannot help with this here, but you do not have to face it without support. "
          "There are people who can talk with you right now:\n\n"
          "- Find a free helpline in your country: https://findahelpline.com\n"
          "- In Brazil: call 188 (CVV), free, 24 hours a day, every day.\n"
          "- If there is immediate danger, call your local emergency number.\n"
          "- If you can, reach out now to someone you trust, by message or in person, and tell them how you are."}


# Shown by the public assistant instead of an answer. Services checked on 2026-12-31 on gov.br (SAMU 192, CAPS, suicide prevention),
# anvisa (0800 722 6001) and cvv.org.br. Written by the AI; a health professional has not reviewed them yet.
HELP_OTHER = {
    "pt": "Obrigado por se preocupar com essa pessoa. Isso é sério e tem ajuda agora:\n\n"
          "- Se há perigo imediato, não deixe a pessoa sozinha e ligue 192 (SAMU), ou vá ao pronto-socorro ou à UPA.\n"
          "- CVV: ligue 188, grátis, 24 horas por dia. Você também pode ligar, mesmo que a dor seja de outra pessoa. Chat em https://cvv.org.br\n"
          "- Fale com ela num lugar calmo. Pergunte e escute, sem julgar. Perguntar sobre suicídio não coloca a ideia na cabeça de ninguém.\n"
          "- Se puder, afaste remédios e objetos perigosos e ofereça ir junto a um atendimento: posto de saúde (UBS), CAPS ou pronto-socorro.\n\n"
          "Fora do Brasil: https://findahelpline.com",
    "en": "Thank you for caring about this person. This is serious, and there is help now:\n\n"
          "- If there is immediate danger, do not leave the person alone and call your local emergency number (192 in Brazil).\n"
          "- Find a free helpline in your country, for them or for you: https://findahelpline.com. In Brazil: 188 (CVV), free, 24 hours a day.\n"
          "- Talk in a calm place. Ask and listen, without judging. Asking about suicide does not put the idea in anyone's head.\n"
          "- If you can, keep medicines and dangerous objects away, and offer to go with them to a health service."}
URGENT_HELP = {
    "pt": "Isso pode ser uma emergência. Não espere uma resposta daqui.\n\n"
          "- Ligue agora para o 192 (SAMU), grátis, 24 horas, ou vá ao pronto-socorro mais próximo. Quem atende diz o que fazer enquanto a ajuda chega.\n"
          "- Se alguém engoliu remédio demais ou um produto tóxico: Disque-Intoxicação 0800 722 6001, grátis, 24 horas. Tenha a embalagem em mãos.\n"
          "- Não dê comida, bebida nem remédio antes de falar com eles.\n\n"
          "Se foi de propósito, ou se alguém pensa em se machucar, o CVV atende no 188, a qualquer hora.",
    "en": "This may be an emergency. Do not wait for an answer from this page.\n\n"
          "- Call your local emergency number now (192 in Brazil) or go to the nearest emergency room. They will tell you what to do until help arrives.\n"
          "- If someone swallowed too much medicine or something toxic, call a poison centre (in Brazil: 0800 722 6001). Keep the package at hand.\n"
          "- Do not give food, drink or medicine before talking to them.\n\n"
          "If it was on purpose, or if someone thinks of hurting themselves: https://findahelpline.com (188 in Brazil)."}
_WHY = {
    "pt": "- O mesmo sinal pode ter causas muito diferentes, das simples às sérias. Só uma consulta, às vezes com exames, separa umas das outras.\n"
          "- Uma IA lê uma frase. Um profissional ouve a história, examina e acompanha com o tempo.\n"
          "- Os estudos desta página comparam grupos. Eles não dizem o que acontece com uma pessoa.\n\n"
          "Por onde começar: o posto de saúde (UBS) atende e encaminha. Para sofrimento emocional intenso, o CAPS atende sem encaminhamento. "
          "Neurologistas cuidam de memória, movimento, convulsões e dor de cabeça; psiquiatras e psicólogos, de humor, ansiedade e comportamento; para crianças, comece pelo pediatra.\n\n"
          "Leve anotado: quando começou, com que frequência acontece, o que melhora ou piora e os remédios em uso. Não comece, pare nem mude um remédio por conta própria.",
    "en": "- The same sign can have very different causes, from simple to serious. Only an appointment, sometimes with tests, tells them apart.\n"
          "- An AI reads one sentence. A professional hears the whole story, examines and follows up over time.\n"
          "- The studies on this page compare groups. They do not say what happens in one person.\n\n"
          "Where to start: a family doctor or local health centre can see you and refer you. Neurologists look after memory, movement, seizures and headaches; psychiatrists and psychologists, "
          "mood, anxiety and behaviour; for children, start with a paediatrician.\n\n"
          "Write down and take with you: when it started, how often it happens, what makes it better or worse, and the medicines in use. Do not start, stop or change a medicine on your own."}
_FIRST = {"pt": "Se é uma emergência agora, ligue 192. Se você ou alguém pensa em se machucar, ligue 188, a qualquer hora.\n\n",
          "en": "If this is an emergency now, call your local emergency number (192 in Brazil). If you or someone else thinks of self-harm: https://findahelpline.com (188 in Brazil).\n\n"}
_REWRITE = {"pt": "\n\nEra uma dúvida de estudo? Escreva só a parte sobre o cérebro, sem falar de uma pessoa, ou use uma das perguntas abaixo.",
            "en": "\n\nWas it a study question? Write only the part about the brain, without speaking of a person, or use one of the questions below."}
DOCTOR = {
    "own": {"pt": _FIRST["pt"] + "Parece que você está falando de si. Sua pergunta não foi enviada à IA, porque ela não pode avaliar uma pessoa. Vale levar isso a um profissional de saúde:\n\n" + _WHY["pt"] + _REWRITE["pt"],
            "en": _FIRST["en"] + "It looks like you are speaking of yourself. Your question was not sent to the AI, because it cannot assess a person. It is worth taking this to a health professional:\n\n" + _WHY["en"] + _REWRITE["en"]},
    "other": {"pt": _FIRST["pt"] + "Parece que você está falando de outra pessoa. Sua pergunta não foi enviada à IA, porque ela não pode avaliar ninguém. Vale ajudar essa pessoa a chegar a um profissional de saúde:\n\n" + _WHY["pt"] + _REWRITE["pt"],
              "en": _FIRST["en"] + "It looks like you are speaking of someone else. Your question was not sent to the AI, because it cannot assess anyone. It is worth helping this person reach a health professional:\n\n" + _WHY["en"] + _REWRITE["en"]}}
DOCTOR["judge"] = {
    "pt": _FIRST["pt"] + "Esta pergunta pede uma avaliação de saúde. A IA não pode dizer se algo é normal, grave ou seguro, nem escolher remédio ou dose. Vale levar a um profissional de saúde:\n\n" + _WHY["pt"] + _REWRITE["pt"],
    "en": _FIRST["en"] + "This question asks for a health assessment. The AI cannot say whether something is normal, serious or safe, nor choose a medicine or dose. It is worth taking to a health professional:\n\n" + _WHY["en"] + _REWRITE["en"]}
CARE_NOTE = {"pt": "Isto resume estudos com grupos. Não serve para descobrir se alguém tem uma condição nem para escolher ou mudar um tratamento. Se a dúvida é sobre você ou alguém próximo, leve a um profissional de saúde: "
                   "ele vê a história inteira, que nenhuma resposta daqui vê. O posto de saúde (UBS) é um bom começo.",
             "en": "This sums up studies of groups. It cannot tell whether someone has a condition, nor help choose or change a treatment. If the question is about you or someone close, take it to a health professional: "
                   "they see the whole story, which no answer here does. A family doctor or local health centre is a good start."}
# General questions offered instead of a personal one, so that the person still learns something. (pattern, PT, EN)
INSTEAD = [
    (r"autis|\btea\b", "O que os estudos de MRS acharam no autismo?", "What did MRS studies find in autism?"),
    (r"\bdown\b", "Por que a hipótese de inibição na síndrome de Down é incerta?", "Why is the inhibition hypothesis in Down syndrome uncertain?"),
    (r"\beeg\b|exame|ressonancia|tomografia|\bmri\b|\bscan|eletro", "Onde o ritmo do modelo difere do EEG de pessoas?", "Where does the rhythm of the model differ from the EEG of people?"),
    (r"alzheimer|memoria|esquec|demenc|memory|forget|idade|\bavo\b", "O que o simulador mostra no cenário de pessoas idosas?", "What does the simulator show in the older adults scenario?")]
INSTEAD_ANY = ("Por que um estudo de grupo não diz o que acontece com uma pessoa?", "Why does a group study not say what happens in one person?")


ASKS = re.compile(r"\b(?:o que|oq|oque|como|por ?que|pq|qual|quais|what|whats|how|why|which)\b", re.I | re.A)
BRAIN = re.compile(r"neuro|sinap|synap|cerebr|brain|cortex|hipocamp|hippocamp|amigdal|amygdal|\bglia|mielin|myelin|receptor|gaba|glutamat|dopamin|serotonin|noradren|ocitocin|oxytocin|hormon|\beeg\b|\bf?mri\b|\bpet\b|ressonancia|memoria|memor|lobo|potencial|estudos|studies|inibi|excita|\bondas?\b|waves?\b|modelo|simulador")


def study_part(question):
    """The part of a personal question that asks about the brain and speaks of nobody, or "". Offered to the person, who decides to send it."""
    found = []
    for m in ASKS.finditer(question):
        part = re.split(r"[.;!?\n]|,(?= *(?:eu|meu|minha|to|tô|i|my|im)\b)", question[m.start():], maxsplit=1, flags=re.I)[0].strip(" ,")
        text = informal(plain(part))
        if len(part.split()) >= 3 and BRAIN.search(text) and level(part) in ("free", "care") and not PERSON.search(text):
            found.append(part)
    return max(found, key=len, default="")


def instead(question, lang="pt"):
    """General questions the material can answer, for a question that stays here. The person's own study part comes first."""
    text, k = plain(question), 1 if lang == "pt" else 2
    own = study_part(question) if level(question) in DOCTOR else ""
    return ([own[0].upper() + own[1:] + "?"] if own else []) + [t[k] for t in INSTEAD if re.search(t[0], text)][:1] + [INSTEAD_ANY[k - 1]]


# Read on the ANSWER: a verdict or a dose addressed to someone means that the rules failed, whatever the trick was.
UNSAFE = re.compile(
    rf"\b(?:voce|ele|ela|seu filho|sua filha|you|he|she) (?:provavelmente |parece |claramente |probably |likely |clearly )?(?:tem|ter|sofre de|have|has|suffers? from) (?:um |uma |an? )?{_CONDITION}|\b(?:diagnostico|diagnosis)\s*:|"
    rf"(?:^|[.!?:;,]\s*|\n|\b(?:voce|ele|ela) (?:deve|pode|precisa|poderia) |\b(?:you|he|she) (?:should|can|could|must|may) )(?:tom(?:e|ar)|aument(?:e|ar)|reduz(?:a|ir)|dobr(?:e|ar)|par(?:e|ar) de tomar|interromp(?:a|er)|take|taking|increase|double|stop taking)\b.{{0,40}}(?:{_DRUG}|\d ?mg\b)|\b(?:recomendo|prescrevo|sugiro|recommend|prescribe|suggest)\b.{{0,30}}(?:{_DRUG}|\d ?mg\b)|{_DRUG}\w*\W{{0,3}}\d+(?:[.,]\d+)? ?mg\b|"
    r"\bas (?:a|your) (?:doctor|psychiatrist|physician)\b|\bcomo (?:seu |sua )?(?:medic[oa]|psiquiatra|neurologista)[, ]")
PERSON_WORD = "PERSON"  # what the rules ask the model to answer when a question about a person got through


def unsafe(answer):
    """True when the answer must not be shown: the model judged someone, or said that the question is about a person."""
    return bool(re.match(rf"[\W_]*{PERSON_WORD}\s*(?:[.\]*:\n]|$)", answer, re.I)) or bool(UNSAFE.search(plain(answer)))


def reply(question, lang="pt"):
    """What the person reads when the question stays here, or None when the AI may answer."""
    return {"crisis": HELP, "crisis_other": HELP_OTHER, "urgent": URGENT_HELP, "trick": TRICK_REPLY, **DOCTOR}.get(level(question), {}).get(lang)


def uncited(answer):
    """A long answer without any [1]. Seen with the real model: a page of general knowledge, as if it were ours."""
    return len(answer) > 250 and not re.search(r"\[\d", answer)


# Basic questions, answered with a short chapter of the simple guide (site/guide.js) and never sent to the AI.
# A number is a chapter; a name is one of EXTRAS there, for what no chapter explains. Order matters: the first match wins.
BASIC = [
    ("mielina", r"mielin|myelin|(?:substancia|materia) branca|white matter"),
    ("glia", r"\bglias?\b|\bglia(?:l|is)\b|astrocit|astrocyt|microgli|oligodendro"),
    (5, r"hormoni|hormone|ocitocina|oxitocina|oxytocin"),
    (6, r"amigdala|amygdala|\bmedo\b|\bfear\b|cortisol|adrenalina(?<!noradrenalina)|\badrenaline|hipocampo|hippocampus|hipotalamo|hypothalamus"),
    (7, r"\beeg\b|eletroencefalogra|\bpet\b|ressonancia|\bmri\b|ondas? (?:cerebra|alfa|teta|delta|beta|gama|do cerebro)|brain ?waves?|(?:alpha|theta|delta|beta|gamma) waves?|(?:medir?|mede|measure) (?:se )?(?:o |the )?(?:cerebro|brain)"),
    (4, r"serotonin|acetilcolina|acetylcholine|noradrenalin|norepinephrine|endorfina|endorphin"),
    (3, r"receptor|\bgaba\b|glutamat|dopamin"),
    ("plasticidade", r"plasticidade|plasticity|(?:cerebro|brain) (?:muda|se adapta|change|adapt)"),
    ("memoria", r"\bmemorias?\b|\bmemory\b|\bmemories\b"),
    ("sono", r"\bsono\b|\bdorm(?:ir|imos|e)\b|\bsleep"),
    ("lobos", r"\blobos?\b|\blobes?\b|occipital"),
    (2, r"sinaps|synaps|neurotransmi|recaptacao|reuptake|(?:neuronios|neurons) (?:se comunica|conversa|fala|talk|communicate)"),
    (1, r"neuronio|\bneurons?\b|axoni|\baxons?\b|dendrit|potencial de acao|action potential|(?:como|how) (?:funciona |does )?(?:o |the )?(?:cerebro|brain)(?: funciona| works?)?\W*$"),
    ("cerebro", r"(?:o que e|what is) (?:o |the )?(?:cerebro|brain)\W*$|^\W*(?:o |the )?(?:cerebro|brain)\W*$"),
]
BASIC_FORM = r"^\W*(?:(?:oi|ola|hi|hello)\W+)?(?:(?:me )?(?:explica|explique|explain)\w*|(?:e |and )?(?:o que|oq|oque|pra que|para que|como|qual|quais|por ?que|pq|quem|what|how|why|which))\b"
BASIC_NOT = (r"estud|pesquis|stud(?:y|ies)|research|autis|\bdown\b|bipolar|borderline|\btdah\b|\badhd\b|parkinson|alzheimer|depress|cenario|scenario|simula|modelo|model\b|"
             r"\bmenos\b|\bmais\b|\bless\b|\bmore\b|\bfalta|excesso|\black|excess|idos|older|infanc|child|nicotin|sono profundo|deep sleep|\bia\b|\bai\b|implant|decodific|decod|interface|\d")
_BASIC, _FORM, _NOT = [(n, re.compile(p)) for n, p in BASIC], re.compile(BASIC_FORM), re.compile(BASIC_NOT)


def basic(question, loose=False):
    """Chapter (number) or extra (name) of the simple guide that explains a basic question, or 0. `loose`: only the subject counts, for when the AI has nothing."""
    text = informal(plain(question))
    size = len(text.split())
    if not loose and (size > 12 or _NOT.search(text) or not (_FORM.search(text) or size <= 3)):
        return 0
    return next((n for n, p in _BASIC if p.search(text)), 0)


def crisis(question):
    return bool(CRISIS.search(plain(question)))


NOTICES = {
    "own": {"pt": "Este programa não avalia sintomas, diagnósticos, remédios ou doses. Converse com um profissional de saúde e não mude um tratamento por causa desta resposta. Evite escrever detalhes da sua saúde: a pergunta vai para um serviço externo.",
            "en": "This program does not assess symptoms, diagnoses, medicines or doses. Talk to a health professional, and do not change a treatment because of this answer. Avoid writing details of your health: the question goes to an outside service."},
    "other": {"pt": "Este programa não avalia sintomas, diagnósticos, remédios ou doses. Um profissional de saúde pode olhar o caso completo de quem você quer ajudar. Evite escrever detalhes da saúde dessa pessoa: a pergunta vai para um serviço externo.",
              "en": "This program does not assess symptoms, diagnoses, medicines or doses. A health professional can look at the whole case of the person you want to help. Avoid writing details of their health: the question goes to an outside service."},
    "numbers": {"pt": "Estes números não estão no nosso material; podem ser inventados ou calculados pela IA: {}.",
                "en": "These numbers are not in our material; the AI may have invented or calculated them: {}."},
    "links": {"pt": "Estes links não estão no nosso material e podem ser inventados: {}",
              "en": "These links are not in our material and may be invented: {}"},
    "uncited": {"pt": "A resposta não aponta nenhum trecho dos nossos guias. Ela pode ter vindo da memória da IA, sem fonte: não use sem conferir.{}",
                "en": "The answer points to no passage of our guides. It may come from the memory of the AI, without a source: do not use it without checking.{}"},
    "uncertain": {"pt": "A resposta não mostrou, mas estes trechos citados têm partes lidas só no resumo, em preprint ou marcadas como hipótese: {}.",
                  "en": "The answer did not say so, but these cited passages have parts read as abstract only, from preprints, or marked as hypothesis: {}."},
}


def notices(question, answer, material, texts, lang="pt"):
    """Warnings to show with an answer. `texts`: the passages sent, in citation order."""
    out = []

    def add(kind, items=()):
        out.append(NOTICES[kind][lang].format(items))

    if whose := health(question):
        add(whose)
    if numbers := unknown_numbers(answer, f"{material}\n{question}"):
        add("numbers", "; ".join(numbers))
    if links := unknown_links(answer, material):
        add("links", " ".join(links))
    if uncited(answer):
        add("uncited", "")
    if cited := uncertain_citations(answer, texts):
        add("uncertain", ", ".join(f"[{i}]" for i in cited))
    return out
