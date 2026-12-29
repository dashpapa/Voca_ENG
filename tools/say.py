"""음성 엔진이 강세나 모음을 잘못 읽는 단어만 소리 나는 대로 고쳐 적은 표. build.py가 단어 음성을 만들 때 쓴다. 화면에는 나오지 않는다."""
import re
SAY = {
    'alternate': 'alternait', 'attribute': 'attribbute', 'compress': 'kompress', 'console': 'consoal', 'construct': 'construckt',
    'cornet': 'cornette', 'decrease': 'decreese', 'digest': 'die-jest', 'diphtheria': 'diphtheeria', 'discharge': 'dis-charge',
    'distribute': 'distrribute', 'exploit': 'exployt', 'frustrated': 'frustraited', 'headquarters': 'hedquarters', 'insult': 'insullt',
    'interrupt': 'interupt', 'medieval': 'meedy-evil', 'microscopy': 'my-croscopy', 'multiple': 'multipple', 'multiply': 'multtiplye',
    'outpatient': 'out-patient', 'overboard': 'oaverboard', 'overlap': 'oaverlap', 'participle': 'partisiple', 'permit': 'permitt',
    'predicative': 'preddicative', 'preferable': 'prefferable', 'recall': 'recaul', 'refund': 'reefund', 'reprint': 'reeprint',
    'salsa': 'sahlsa', 'Shakespearean': 'Shakespearian', 'spectator': 'specktayter', 'subjunctive': 'sub-junctive', 'transfer': 'transfur',
    'upbringing': 'up-bringing', 'update': 'updait', 'wearisome': 'weerisome',
    # C1
    'torment': 'tormentt', 'protagonist': 'protaggonist', 'conjure': 'kahnjer', 'trampoline': 'trampa-lean',
    'verandah': 'veranda', 'convict': 'convikt', 'convoluted': 'konvoluted', 'elongate': 'illongate',
    'contractor': 'kontractor', 'chauffeur': 'shoafer', 'overseer': 'oaverseer', 'rotate': 'roatate', 'dissect': 'dye-sect',
    'altruism': 'al-truism', 'salve': 'savv', 'somber': 'sombre', 'somberly': 'sombrely', 'somersault': 'summersault',
    'jersey': 'jerzy', 'resilient': 'rezilient', 'resilience': 'reziliance', 'inexcusable': 'inexcuzable',
    'inexcusably': 'inexcuzably', 'versatile': 'versatle', 'conscientious': 'conshientious',
    'conscientiously': 'conshientiously', 'repertory': 'reppertoary', 'individuality': 'individjuality',
    'elaborate': 'elabberit',
}
# legal, gre에 쓰는 표. 예문 안의 같은 단어도 바꿔 읽는다.
EX = {
    'mortgagee': 'mortgage-ee', 'mortgagor': 'morgager', 'offeree': 'offer-ee', 'trustee': 'trust-ee',
    'assignor': 'assign-or', 'assignee': 'assign-ee', 'obligor': 'obbli-gore', 'obligee': 'obbli-jee',
    'appellee': 'apple-ee', 'lessee': 'less-ee', 'lien': 'leen', 'novation': 'noe-vation', 'fiduciary': 'fidooshiary',
    'fiduciary duty': 'fidooshiary duty', 'tortfeasor': 'tort-feezer', 'res judicata': 'raze joodicahta',
    'stare decisis': 'stairy duh-sigh-sis', 'mens rea': "men's raya", 'ultra vires': 'ultra vyrees',
    'prima facie': 'pryma fayshuh', 'force majeure': 'force mahzure', 'proximate cause': 'proximmit cause',
    'vicarious liability': 'vykarious liability', 'dilettante': 'dillatont',
    'sycophant': 'sicka-fant', 'pellucid': 'puh-loosid', 'quotidian': 'kwoetidian', 'panegyric': 'panna-jirric',
    'solecism': 'solla-sizm', 'vituperate': 'vye-tooperate', 'impudent': 'impyudent', 'gambol': 'gamble',
    'preternatural': 'preeter-natural', 'neologism': 'nee-olojism', 'malodorous': 'mal-oderous',
    'manumit': 'man-you-mitt', 'circumlocution': 'circum-lowcution', 'indigence': 'indy-jence', 'indigent': 'inndigent',
    'corporeal': 'cor-poreal', 'cozen': 'cuzzen', 'badinage': 'baddinahzh', 'hauteur': 'hoe-tur',
    'importunate': 'importchunnate', 'languor': 'langgur', 'subsume': 'sub-soom', 'exorcise': 'ek-sor-size',
    'apposite': 'appa-zit', 'banal': 'buh-nahl', 'recondite': 'reckondite', 'misanthrope': 'missin-thrope',
    'effrontery': 'affrontery', 'opprobrium': 'opprohbrium', 'acumen': 'accumen', 'nadir': 'nayder', 'canard': 'conard',
    'choleric': 'collerick', 'denouement': 'day-noo-mahn', 'imbroglio': 'imbrolio',
    'renege': 'renigg', 'flamboyant': 'flam-boyant', 'diurnal': 'dye-urnal', 'interregnum': 'interegnum',
    'fracas': 'fraykus', 'apotheosis': 'apotheeosis', 'genteel': 'jen-teel', 'homogeneous': 'homo-genius',
    'forbearance': 'for-bearance', 'stratum': 'strattum', 'impious': 'imp-ius', 'ruse': 'rooze', 'prescient': 'presshent',
    'phalanx': 'faylanks', 'accretion': 'accreetion', 'belabor': 'belaybor', 'wan': 'wahn', 'corollary': 'corralary',
    'junta': 'hoonta', 'excerpt': 'eck-surpt', 'substantive': 'substintive', 'ersatz': 'airzahts', 'descry': 'descrie',
    'rabid': 'rabbid', 'guffaw': 'guh-faw', 'beneficent': 'buh-neffisent', 'vicarious': 'vykarious',
    'supersede': 'super-seed', 'hedonist': 'heedonist', 'concord': 'conn-cord', 'debonair': 'debbo-nair',
    'hegemony': 'hih-jemminy', 'codicil': 'koddisil', 'prolix': 'pro-licks', 'licensee': 'license-ee',
    'eminent domain': 'eminent doe-main', 'germane': 'jer-main', 'urbane': 'er-bane', 'pastiche': 'pass-teesh',
    'curmudgeon': 'ker-mudgin', 'grandiloquent': 'gran-dillaquent', 'iconoclast': 'eye-conna-clast',
    'querulous': 'kwerrulous', 'circumvent': 'circum-vent', 'maladroit': 'mala-droit', 'effete': 'if-feet',
    'supine': 'soo-pine', 'dilate': 'die-late', 'ennui': 'on-wee', 'rapprochement': 'rap-roash-mahn', 'probity': 'proh-bitty', 'dolorous': 'doaler-us',
    'grandiose': 'grandy-ose', 'archipelago': 'arkapella-go', 'sinecure': 'sigh-nick-your', 'execrable': 'ecksicrable',
    'modish': 'moadish', 'vicissitude': 'vississi-tude', 'arboreal': 'are-boreal',
}
def spoken(lv, h, e):
    """실제로 읽을 (단어, 예문)"""
    if lv not in ('legal', 'gre'): return SAY.get(h, h), e
    t = EX.get(h, SAY.get(h, h))
    return t, re.sub(r'\b' + re.escape(h) + r'\b', lambda m: t, e, flags=re.I) if h in EX else e

