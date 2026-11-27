# Recebe as strings, calcula o valor das letras, relaciona os números e imprime na tela a relação entre o nome e a
# personalidade descrita na numerologia.

import textwrap
import unicodedata

KOLUMNOJ = 100
ALFABETO = 'abcdefghijklmnopqrstuvwxyz'
PITAGORA_TABELO = {
    litero: (indekso % 9) + 1
    for indekso, litero in enumerate(ALFABETO)
}

VOKALOJ = frozenset('aeiouy')
KONSONANTOJ = frozenset(PITAGORA_TABELO) - VOKALOJ
MAJSTRAJ_NOMBROJ = frozenset((11, 22))

ENKONDUKO_MOTIVIGO = (
    'O número de motivação representa, como diz o próprio nome, a vida interna da pessoa, seu lado afetivo, '
    'seu comportamento dentro de casa, com a família, com amigos íntimos e o tipo de personalidade que '
    'demonstra na vida amorosa. É aquele aspecto da pessoa que só quem a conhece na intimidade tem acesso.'
)

FONTOJ_MOTIVIGO = (
    'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
    'wemystic.com.br/artigos/numerologia-da-alma-descubra-o-seu-numero-de-motivacao/',
)

ENKONDUKO_PERSONECO = (
    'O número da personalidade reflete a personalidade pública, a maneira como a pessoa se comporta fora de '
    'casa, ou seja, na sociedade, no trabalho, na escola, nas festas. É a primeira impressão que a pessoa '
    'causa, aquilo que os outros veem no indivíduo ao ter contato social pela primeira vez, ou ainda aquilo '
    'que se ouve falar da pessoa, a marca que ela deixa no imaginário de quem a observa de longe.'
)

FONTO_PERSONECO = ('linhadasaguas.com.br/numero-da-personalidade',)

FONTOJ_PERSONECO_MAJSTRAJ = (
    'linhadasaguas.com.br/numero-da-personalidade',
    'numerologianasuaessencia.blogspot.com.br/2010/10/estudo-das-consoantes-no-nome',
)

PRISKRIBOJ_ESPRIMO = {
    1: {
        'titolo': 'Número 1 – Guia os outros e os representa',
        'enkonduko': (
            'Para a Numerologia, o número 1 é o número que significa início, recomeços e novos ciclos; é um número '
            'único e absoluto. Ele está ligado diretamente à energia da criatividade, originalidade e poder. '
            'De energia masculina, o 1 tem ímpeto, força e assertividade típicas dos homens. Tem como '
            'características marcantes a liderança, a ambição, a coragem, a autoconfiança e a independência. '
            'Representa a unidade de Deus, a Trindade, o Pai, o poder supremo.'
        ),
        'sekcioj': (
            ('LADO POSITIVO:', 'São líderes por natureza, ambiciosos e resilientes. Destacam-se pela sua resiliência.'),
            ('LADO NEGATIVO:', 'Facilmente caem no autoritarismo. Podem mostrar-se egoístas e cínicos.'),
            ('PALAVRAS-CHAVE PARA AUTOCONHECIMENTO:', 'Início, Individualidade, Conquista, Coragem, Iniciativa.'),
            ('DICAS PARA SER FELIZ:', 'Não se deixe levar pelo egoísmo. Estimule a partilha. Verá o poder da dádiva.'),
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'São pessoas muito positivas, estão sempre pensando pelo lado bom. São ousados, criativos, '
                'autoconfiantes e pioneiros em tudo que fazem. Não desistem nunca, são muito obstinados e corajosos. '
                'Ambiciosos, buscam a sua independência financeira e emocional sempre. São líderes natos, prezam pela '
                'sua individualidade e gostam de comandar.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'O seu excesso de autoconfiança e seu gosto por comandar podem gerar características de prepotência, '
                'egocentrismo e autoritarismo. Têm aversão ao fracasso e, quando isso acontece, podem se tornar até '
                'agressivos ou se render à solidão. São muito orgulhosos e um tanto inflexíveis quanto aos seus pontos '
                'de vista. Apesar de serem muito ativos, têm também um forte lado preguiçoso.',
            ),
            (
                'NÚMERO 1 NO AMOR E NOS RELACIONAMENTOS:',
                'Gostam de comandar no relacionamento, geralmente tomam a frente das decisões. São muito dedicados no '
                'amor e nos relacionamentos; o romance é muito importante para eles. Mas, como tendem a ser egoístas, '
                'têm de aprender a se controlar para deixar que o parceiro também se manifeste nesse relacionamento. '
                'Estão sempre dispostos a experimentar coisas novas, viver aventuras, muita emoção e diversão. Os '
                'parceiros precisam ser bastante pacientes, pois eles se aborrecem facilmente, ficam emburrados, mas '
                'depois passa e o bom humor volta.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 1:',
                'Seu espírito de liderança pode ser estimulado e domado em esportes e jogos com os amigos, não apenas '
                'no trabalho. Saber gerir esse espírito aliado à diversão e à descontração vai fazer com que você '
                'consiga controlá-lo com maior facilidade. É importante também valorizar cada vitória, já que o '
                'fracasso o atormenta. No amor, não tente impor suas ideias; tente sempre argumentar e ouvir o seu '
                'parceiro, pois a opinião dele deve ser sempre tão importante quanto a sua. Evite o autoritarismo e o '
                'egoísmo.',
            ),
        ),
        'kongrueco': (
            'Altamente compatível com 2 e 6.',
            'Incompatível com 8 e 1.',
            'Pode ser feliz e desenvolver bons laços com 5 e 7.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-1/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    2: {
        'titolo': 'Número 2 – Colabora e facilita',
        'enkonduko': (
            'O número 2 representa a dualidade, os polos positivos e negativos que entram em equilíbrio e buscam a '
            'harmonia. A energia deste número é essencialmente positiva, passiva e de complementação. Representa a '
            'mãe, que gera, nutre e acolhe. É o número da sensibilidade, da intuição, da ponderação e do '
            'conhecimento. Através do seu poder conciliador e pacificador, consegue equilibrar forças opostas. '
            'Representa a busca do equilíbrio espiritual do homem.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'São pessoas extremamente pacientes, atenciosas e solidárias. Tratam a tudo e a todos com a '
                'diplomacia, amabilidade e espírito de colaboração que lhes são característicos. São pessoas muito '
                'receptivas, modestas e companheiras.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'A dualidade característica deste número traz muita indecisão e insegurança aos nativos do número 2 na '
                'numerologia. A submissão, timidez e passividade também são características frequentes.',
            ),
            (
                'NÚMERO 2 NO AMOR E NOS RELACIONAMENTOS:',
                'São excelentes parceiros amorosos. São compreensivos, carinhosos e adoram encher o seu parceiro de '
                'carinhos e mimos. São um tanto recatados quando o assunto é sexo devido à sua timidez, têm medo de se '
                'aventurar no amor. Têm dificuldade em se relacionar com as pessoas de início, mas depois se soltam e '
                'se tornam muito sociáveis e amáveis.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 2:',
                'É preciso não ter medo de expressar seus sentimentos nem esconder suas emoções. Evite a dependência '
                'emocional das outras pessoas; busque a sua completude sozinho para que os outros sejam seus '
                'companheiros e não a sua essência. Desenvolva seu espírito cooperativo e sociável.',
            ),
        ),
        'kongrueco': (
            'Altamente compatível com 2, 4, 6, 3 e 5.',
            'Incompatível com 7, 1, 8 e 9.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-2/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    3: {
        'titolo': 'Número 3 – Diverte e alegra',
        'enkonduko': (
            'O número 3 é o algarismo que representa a comunicação. Ele estimula a expansão da criatividade, a '
            'sociabilidade entre as pessoas e o movimento. Está relacionado com o mundo exterior e com a expressão do '
            'homem dentro da sociedade, por isso é tão ligado à comunicação e à interação social. Dentro do '
            'significado religioso, significa o Espírito Santo e a sabedoria da alma humana.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'Quem tem a influência do número 3 tem muito otimismo e bom gosto. São os reis da comunicação, '
                'comunicam-se muito bem e com qualquer pessoa. São pessoas muito sociáveis e cordiais com todos ao seu '
                'redor. São talentosos, pois têm muita criatividade e entusiasmo pelas artes e cultura.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'O número 3 também provoca nas pessoas o exibicionismo, a vontade de aparecer, a superficialidade e a '
                'ostentação. Como gosta muito de se comunicar, pode acabar falando demais e ganhar um espírito '
                'fofoqueiro, daqueles que até aumentam a fofoca com uma mentirinha. Certa imaturidade e dispersão '
                'também são comuns.',
            ),
            (
                'NÚMERO 3 NO AMOR E NOS RELACIONAMENTOS:',
                'Os nativos do número 3 no amor são divertidos e estão sempre dispostos a agradar o seu parceiro, '
                'encarando novidades com entusiasmo. Eles, no entanto, gostam de ter o seu espaço privado para ficar '
                'sozinhos de vez em quando e ter contato com amigos e familiares para se sentirem completos. Quando '
                'alguém é muito ciumento ou tenta prendê-los, eles ficam infelizes, inquietos e acabam pulando fora. '
                'Em um relacionamento equilibrado eles são românticos, sedutores, alegres, sociáveis e transmitem '
                'muita confiança para o seu parceiro.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 3:',
                'Todos sabem que você é talentoso; não é preciso ficar exibindo as suas habilidades o tempo todo, pois '
                'isso pode irritar. Cuidado também com as suas críticas: muitas vezes isso pode inibir as pessoas ao '
                'seu redor, que passam a ter sempre medo das suas opiniões. Não reprima a sua criatividade e o seu '
                'jeito de ser, apenas pense duas vezes antes de falar algo para alguém que você não gostaria de ouvir.',
            ),
        ),
        'kongrueco': (
            'Altamente compatível com 3, 1, 5 e 9.',
            'Incompatível com 2, 4, 6, 7 e 8.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-3/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    4: {
        'titolo': 'Número 4 – Responsabiliza e cumpre metas',
        'enkonduko': (
            'O número 4 representa segurança e estabilidade, pois é a base da pirâmide, firme e estável. É um símbolo '
            'de racionalidade, ordem, organização e de tudo que é concreto. A estabilidade e a segurança deste número '
            'trazem também fidelidade e conservadorismo aos seus nativos. A confiança que uma pessoa do número 4 '
            'representa é inabalável. É um número perfeito, que representa a concretização de objetivos, incentiva o '
            'senso prático e a disciplina, dá força de vontade e fortalece o poder próprio.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'São pessoas muito leais, organizadas, disciplinadas e estáveis. Resolvem tudo com base na calma, '
                'trabalho e cautela. São tradicionais e dedicam sua vida aos outros com muito amor, confiança e '
                'honestidade. Sua franqueza é símbolo da sua verdade. São trabalhadores dedicados.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'São excessivamente rígidos consigo mesmos e com as pessoas ao seu redor, tendendo a ser demasiado '
                'críticos com os outros e magoar as pessoas. Ao mesmo tempo, são inseguros e precisam da opinião alheia '
                'sobre tudo o que vão fazer. Entretanto, são cabeça-dura e têm dificuldade em ser flexíveis. Apegam-se '
                'muito facilmente ao passado, não deixando o passado ir embora. São um bocado avarentos e '
                'conformistas.',
            ),
            (
                'NÚMERO 4 NO AMOR E NOS RELACIONAMENTOS:',
                'São extremamente perfeccionistas no amor, querem ser os parceiros perfeitos e, para isso, gostam de '
                'seguir fórmulas tradicionais e não inovar muito. São muito constantes, estáveis e confiáveis quando '
                'estão em um relacionamento, mas também não suportam viver em uma relação estagnada. Se houver algum '
                'problema atrapalhando a harmonia do casal, eles querem conversar logo e resolver.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 4:',
                'Não se deixe oprimir pelas suas responsabilidades, principalmente em relação ao seu trabalho. Tenha '
                'cuidado para não viver pelas suas responsabilidades e obrigações em vez de guiá-las através da sua '
                'necessidade. Diante de conflito com outras pessoas, converse, não discuta. Não perca a cabeça: nem '
                'todo mundo tem uma mente tão tradicional e conservadora quanto você, e tudo bem se as pessoas pensam '
                'diferente — isso é saudável, não tente convencê-las do contrário. Evite prometer coisas que você não '
                'tem certeza se pode cumprir, pois essa promessa irá te atormentar até que você consiga cumpri-la.',
            ),
        ),
        'kongrueco': (
            'Altamente compatível com 2, 6 e 7.',
            'Incompatível com 3 e 5.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-4/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    5: {
        'titolo': 'Número 5 – Rompe as regras e as questiona',
        'enkonduko': (
            'O número 5 é o algarismo que representa a estrela de 5 pontas, o Pentagrama, a representação do Homem '
            'diante do Universo. O pentagrama tem o significado de evolução, de liberdade, do sentimento de aventura '
            'que leva ao crescimento pessoal e do universo. O número 5 representa também as viagens internas e '
            'externas, a versatilidade em pessoa. É um número de movimento, da velocidade, da agitação que acaba com '
            'qualquer estabilidade e limitação que venha pela frente. É um número transgressor, símbolo da evolução.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'Quem é nativo do número 5 tem características empreendedoras e aventureiras. São pessoas muito '
                'versáteis e que adoram a sua liberdade. São sensuais e inteligentes, com a curiosidade e a vontade de '
                'mudança à flor da pele.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'O senso de aventura em excesso gera irresponsabilidade, falta de objetivos na vida, inquietação e '
                'infidelidade em seus relacionamentos. São muitos ímpetos que surgem ao mesmo tempo, e isso gera '
                'ansiedade, instabilidade e impulsividade.',
            ),
            (
                'NÚMERO 5 NO AMOR E NOS RELACIONAMENTOS:',
                'São pessoas extremamente sensuais e atraentes, possuem magnetismo pessoal que faz com que tenham '
                'diversos pretendentes. Sua sexualidade é intensa, quase agressiva, cheia de energia. Quando estão em '
                'um relacionamento costumam se entregar de cabeça, desde que não cortem a sua liberdade. Têm tendência '
                'a querer ter mais de um parceiro ao mesmo tempo ou a fugir da fidelidade.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 5:',
                'Estimule o seu lado aventureiro e curioso, mas não deixe que este ímpeto te torne irresponsável e '
                'inconsequente. Algumas tarefas de rotina são muito chatas, mas precisam ser feitas, não adianta '
                'pestanejar. O melhor é resolvê-las e ficar livre delas. Aceite as mudanças e não tente fazer uso '
                'inadequado da liberdade pessoal que deseja ter.',
            ),
        ),
        'kongrueco': (
            'Altamente compatível com 5 e 3.',
            'Incompatível com 9, 1 e 4.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-5/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    6: {
        'titolo': 'Número 6 – Mantém as tradições e a família',
        'enkonduko': (
            'Na Numerologia, o número 6 é o algarismo do equilíbrio e da harmonia. É um número conciliador, '
            'relacionado diretamente com a justiça, a verdade e a honestidade. Ele representa a harmonia e a '
            'organização do lar e da família, mas também tem estreitas ligações com as manifestações artísticas. O 6 '
            'representa o amor, a fidelidade, a honestidade, a solidariedade, a tolerância e a inteligência.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'Quem é nativo do número 6 é uma pessoa generosa, conciliadora e muito estável. São pessoas muito '
                'companheiras, que se preocupam com o seu lar, com sua família e com seus amigos. Têm um senso de '
                'justiça e honestidade apurados. São muito equilibrados e procuram a harmonia em todas as relações.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'São pessoas um tanto acomodadas com a sua vida, e isso costuma gerar problemas de relacionamento. '
                'Gostam de se fazer de vítima e têm espírito de mártir. São excessivamente ciumentos, guardam mágoas '
                'e rancores antigos e têm muita dificuldade em aceitar a realidade.',
            ),
            (
                'NÚMERO 6 NO AMOR E NOS RELACIONAMENTOS:',
                'No sexo, eles aparentam ser pessoas quietas e passivas, mas na verdade fazem de tudo para dar prazer '
                'ao seu parceiro. São dominadores e possessivos, por isso muitas vezes sentem-se inseguros em relação '
                'aos sentimentos. São muito ciumentos. Como conciliadores, eles sempre buscam a paz e a harmonia no '
                'relacionamento, tentando sempre resolver as diferenças com calma e muita conversa. São apegados ao '
                'lar e à família e acham importante o contato constante.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 6:',
                'Você precisa aceitar as coisas como elas são; há situações em que não vale a pena ser teimoso. '
                'Valorize a sua solidariedade e incentive os outros a serem como você, mas cuidado para não impor sua '
                'vontade aos demais. Controle o seu ciúme, pois ele só irá prejudicar sua relação com as demais '
                'pessoas.',
            ),
        ),
        'kongrueco': (
            'Altamente compatível com 2 e 6.',
            'Incompatível com 7 e 9.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-6/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    7: {
        'titolo': 'Número 7 – Analisa de maneira científica e busca os detalhes',
        'enkonduko': (
            'O número 7 é o algarismo que representa a espiritualidade. O 7 é um número muito marcante na '
            'numerologia; é o número da perfeição, que integra o mundo, e o símbolo da totalidade do Universo em '
            'transformação. Sete são os dias da semana, as cores do arco-íris, as maravilhas do mundo. Está ligado à '
            'introspecção, ao ocultismo, à pesquisa da espiritualidade e à reflexão que leva à sabedoria. É a busca '
            'por aquilo que não se vê, a meditação, o descanso, a busca da paz interior. É o número que aproxima o '
            'homem de Deus.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'Quem é nativo do número 7 na numerologia tem por característica a tranquilidade, a intuição apurada, '
                'a sabedoria e a introspecção. São pessoas meticulosas, lógicas, donas de grande perfeccionismo e '
                'autocontrole. Gostam de se aprofundar em tudo o que fazem e investigar tudo, pois querem ter '
                'conhecimento sobre todas as coisas.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'Podem se tornar pessoas melancólicas e solitárias. São desligados, não estabelecem objetivos e acabam '
                'se perdendo e esquecendo o sentido da vida. São excessivamente críticos e autocríticos. Exigem demais '
                'de si mesmos e acabam se excluindo de grupos de amigos e familiares.',
            ),
            (
                'NÚMERO 7 NO AMOR E NOS RELACIONAMENTOS:',
                'O amor na vida dos nativos do número 7 é algo difícil de definir e compreender. Eles têm desinteresse '
                'pelas coisas materiais, por isso não se ligam a presentes e datas. Sua preocupação com o mundo '
                'espiritual é muito forte, o que os torna companheiros excêntricos. São muito intuitivos e por isso '
                'precisam ter momentos solitários em sua vida, mas sentem falta de ter um companheiro e precisam '
                'balancear os momentos sozinhos e os momentos com companhia. Eles atingem níveis extremos de intimidade '
                'com os seus parceiros, se jogam de cabeça, mas são propensos a confiar demais e a sofrer decepções '
                'amorosas por causa disso.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 7:',
                'Você precisa respeitar a sua necessidade de ficar só, mas não a estimule em excesso: todo mundo '
                'precisa de companhia e você não é diferente. Tente entender o seu próprio mundo, desvendar os seus '
                'próprios segredos e refletir sobre o que há dentro de si; assim será mais fácil entender as suas '
                'atitudes e lidar com as atitudes alheias.',
            ),
        ),
        'kongrueco': (
            'Altamente compatível com 7, 4 e 9.',
            'Incompatível com 6 e 2.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-7/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    8: {
        'titolo': 'Número 8 – Faz justiça e promove a prosperidade',
        'enkonduko': (
            'O número 8 representa na Numerologia a vitória, a prosperidade e a superação. Este algarismo representa '
            'pessoas que sabem gerir bem o seu dinheiro e o seu poder. São responsáveis, apreciadores de bens '
            'materiais e do reconhecimento do seu poder. Seu caminho mostra como se dedicaram e se transformaram '
            'para chegar até o topo da montanha e adquirir seu prestígio movidos à pura ambição. É símbolo da luta, '
            'dos enfrentamentos e da guerra pessoal, mas sempre dotados de muita justiça, honestidade, senso ético e '
            'moral. O 8 simboliza também o renascimento, a renovação, a regeneração e a vitória pessoal através do '
            'enriquecimento.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'Quem nasce sob a influência do número 8 vem ao mundo com espírito de liderança, eficiência e '
                'disposição para lutar pelo poder e pelo prestígio. São muito ligados ao sucesso e à riqueza, mas tudo '
                'com muita justiça e honestidade. São perseverantes e não se deixam abater pelas dificuldades. São '
                'muito autoconfiantes, verdadeiros e compreensivos.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'São demasiado ambiciosos, com sede pelo poder, e isso gera um materialismo desenfreado. Em busca dos '
                'seus objetivos materiais eles se tornam arrogantes, intolerantes e autoritários. Sua teimosia e '
                'impaciência geram discórdias.',
            ),
            (
                'NÚMERO 8 NO AMOR E NOS RELACIONAMENTOS:',
                'Sua sexualidade é tão intensa que chega a ser agressiva. Adoram desafios e têm tendência a se '
                'envolver em relacionamentos complicados. Quando se envolvem são bastante responsáveis e passam '
                'segurança no relacionamento. No entanto, o seu parceiro não deve se envolver nos seus assuntos de '
                'negócios, pois eles se tornam intolerantes, frios e arrogantes.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 8:',
                'Controle a sua arrogância e o autoritarismo, pois isso irá magoar as pessoas e elas irão se afastar '
                'de você; preze sempre pela diplomacia. Use o seu dinheiro e o seu poder de forma correta, pautado na '
                'justiça e na honestidade.',
            ),
        ),
        'kongrueco': (
            'Altamente compatível com 2, 6 e 3.',
            'Incompatível com 8 e 1.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-8/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    9: {
        'titolo': 'Número 9 – Ultrapassa e expande os limites',
        'enkonduko': (
            'O número 9 simboliza o fim de um ciclo e começo de outro. É um algarismo associado ao altruísmo, à '
            'generosidade, à fraternidade e à espiritualidade. Seu significado é de compreensão, realização, '
            'universalidade e compaixão. O símbolo de realização é o mais alto que um ser humano pode alcançar: '
            'depois de ultrapassar o seu ego, ele é capaz de amor universal e incondicional. A sua espiritualidade é '
            'elevada e por isso ele possui muita sabedoria. É considerado o número auge, em plenitude, na totalidade '
            'do ser.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'São pessoas únicas, capazes de sentir o amor universal, algo raro e difícil. São muito tolerantes, '
                'pacientes e generosos. Possuem uma forte espiritualidade e fé; nada é capaz de abalar sua crença. Têm '
                'respeito e carinho por tudo e por todos.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'Sua fé inabalável gera brecha para o fanatismo religioso, para pessoas que querem pregar a sua '
                'religiosidade o tempo todo, e isso incomoda a muitas pessoas. Eles acabam solitários e se sentindo '
                'fracassados. Fazem sacrifícios desnecessários e depois se arrependem de não terem aproveitado a vida.',
            ),
            (
                'NÚMERO 9 NO AMOR E NOS RELACIONAMENTOS:',
                'Quando os nativos do número 9 se apaixonam, eles se tornam grandes amantes, dóceis e dedicados. O '
                'número 9 é o número das pessoas prestativas e bem-dispostas. Sua simpatia e disposição fazem com que '
                'eles possam ser dominados facilmente. Eles gostam de demonstração de amor e estão sempre fazendo os '
                'seus parceiros se sentirem amados. Assumem os problemas do parceiro para si e querem enfrentá-los '
                'juntos. Quando infelizes, podem recorrer a táticas de abuso emocional e intimidação.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 9:',
                'A confiança é peça-chave para as pessoas do número 9. A sua fé e confiança fazem com que confiem '
                'demais nas pessoas e se decepcionem. É preciso dosar a confiança para não ser passado para trás ou '
                'ficar muito triste quando alguém diz que não confia em você. Você tem o dom de desenvolver o amor '
                'universal, a compreensão e a compaixão nas pessoas — use esse dom!',
            ),
        ),
        'kongrueco': (
            'Altamente compatível com 9, 7 e 4.',
            'Incompatível com 1 e 5.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-9/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    11: {
        'titolo': 'Número 11 – Não se encaixa em nenhum grupo específico',
        'enkonduko': (
            'O número 11 é um número mestre, um número perfeito que representa o idealismo do homem na busca pela sua '
            'própria espiritualidade e pelo contato com Deus. Este número tem um forte magnetismo para os ideais '
            'humanos, e quem nasce sob essa influência tem a intuição e a sensibilidade muito aguçadas. Este número é '
            'voltado para as pessoas que buscam o bem da humanidade, que têm ideias avançadas e elevadas para a '
            'evolução do Homem.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'São pessoas idealistas, que seguem a sua intuição e o seu coração o tempo todo. Possuem paciência '
                'inigualável, sabedoria nata e poderes extrassensoriais. São voltados para os assuntos místicos, '
                'possuem senso humanitário acentuado, gostam de trazer o bem para todos ao seu redor e são '
                'reconhecidos pela sua simpatia.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'Suas características de espiritualidade e elevação, quando não são bem geridas, podem dar brecha para '
                'a existência do fanatismo, charlatanismo, pragmatismo e cinismo. Há pessoas do número 11 que ficam '
                'desorientadas com sua sensibilidade e intuição, passam a se sentir superiores aos demais, e se tornam '
                'desonestas, preguiçosas e mesquinhas.',
            ),
            (
                'NÚMERO 11 NO AMOR E NOS RELACIONAMENTOS:',
                'O onze é um dos números mais românticos de toda a numerologia. Eles idealizam o relacionamento, só '
                'veem o lado bom do seu parceiro e são extremamente atenciosos. Procuram em seus parceiros um '
                'companheiro para a vida e tentam fazê-los felizes de toda maneira. Costumam ser muito tolerantes em '
                'suas diferenças e aceitam as ideias e opiniões, mesmo que sejam divergentes.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 11:',
                'Leve a sua intuição a sério: ela é muito poderosa e será sempre pertinente avaliá-la antes de tomar '
                'decisões. Saiba também diferenciar intuição de vontade, pois são coisas bem diferentes.',
            ),
        ),
        'kongrueco': (
            'Compatível com 2, 4, 6, 3 e 5.',
            'Incompatível com 7, 1, 8 e 9.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-11/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
    22: {
        'titolo': 'Número 22 – Tenta realizar o impossível',
        'enkonduko': (
            'O número 22 é um número mestre que representa o mundo material, o mundo concreto. Ele está relacionado a '
            'tudo que envolve a construção, o trabalho, o poder e também o otimismo. O número 22 simboliza a '
            'transformação dos desejos e necessidades humanas em realidade, com o seu espírito empreendedor, '
            'perspicácia e raciocínio lógico afiado.'
        ),
        'sekcioj': (
            (
                'CARACTERÍSTICAS POSITIVAS:',
                'São pessoas muito generosas, mão aberta, daquelas que não medem esforços para ajudar quem podem. São '
                'donas de um raciocínio invejável, muito sagazes e, com espírito empreendedor, sabem transformar '
                'sonhos em realidade. São otimistas e muito leais.',
            ),
            (
                'CARACTERÍSTICAS NEGATIVAS:',
                'São pessoas que têm tendências opostas: ou se tornam vaidosas em excesso, ou sofrem de um complexo de '
                'inferioridade de se acharem piores do que todos ao seu redor. Falta determinação para concluir os '
                'seus projetos e detestam que as pessoas apontem esse defeito, reagindo com cinismo.',
            ),
            (
                'NÚMERO 22 NO AMOR E NOS RELACIONAMENTOS:',
                'No amor, os nativos do número 22 da numerologia são pessoas de extremo: é tudo ou nada. Não se '
                'entregam parcialmente — ou gostam demais da pessoa, ou não se envolvem de jeito nenhum. É preciso ter '
                'cuidado com esse lado extremista, pois uma pessoa que é para eles o amor de sua vida pode se tornar '
                'o seu pior inimigo caso o relacionamento não dê certo.',
            ),
            (
                'DICAS PARA PESSOAS NATIVAS DO NÚMERO 22:',
                'A dica é: liberte-se, entregue-se, não pondere tanto. Tente ver os outros com suas individualidades, '
                'não como um espelho de si mesmo; as pessoas são diferentes de você, e isso é natural e saudável.',
            ),
        ),
        'kongrueco': (
            'Compatível com 2, 6, 7 e 11.',
            'Incompatível com 3 e 5.',
        ),
        'fontoj': (
            'wemystic.com.br/significado-do-numero-22/',
            'linhadasaguas.com.br/numero-de-expressao-motivacao-e-personalidade/',
        ),
    },
}

PRISKRIBOJ_MOTIVIGO = {
    1: {
        'titolo': 'Número 1 – Independente, individualista, tende a comandar as relações',
        'teksto': (
            'Você é uma pessoa que carrega dentro de si uma urgência em ser independente, dirigir a sua própria vida, '
            'andar com as próprias pernas e viver conforme aquilo que acredita. Tem um espírito de liderança muito '
            'forte, gosta de assumir compromissos ousados e sente-se impulsionado a reger. Conduz as pessoas com '
            'coragem e confiança, tem boa autoconfiança e acredita que o seu julgamento se sobressai frente às demais '
            'pessoas. Analisa muito antes de tomar uma decisão e, quando toma, normalmente não volta atrás. É uma '
            'pessoa inteligente e esperta, detesta a rotina ou qualquer outra coisa que a prenda, que limite a sua '
            'liberdade e independência. Tem tendência a ser muito individualista e um tanto autoritária.'
        ),
    },
    2: {
        'titolo': 'Número 2 – Dependente, sensível, tende a ser conduzido e a se adaptar',
        'teksto': (
            'Se o seu número da alma é o número 2, a busca pela paz e pela harmonia deve ser uma prioridade em sua '
            'vida. São pessoas diplomáticas, atenciosas e gentis. Uma característica marcante das pessoas do número 2 '
            'é a sensibilidade: são extremamente sensíveis, emocionais e preocupam-se muito com os sentimentos dos '
            'outros. Evitam ferir os outros a todo custo, a ponto de se submeterem às vontades alheias. Gostam de '
            'trabalhar em equipe e têm mais talento para ser lideradas do que para ser líderes. Outra característica '
            'forte é a indecisão: são muito indecisas pela carência de confiança; é preciso trabalhar a autoconfiança '
            'e domar a timidez para equilibrar as emoções e tomar decisões sábias. Normalmente, têm um excelente '
            'gosto musical e dom para compreender música e outras artes.'
        ),
    },
    3: {
        'titolo': 'Número 3 – Alegre, criativo e de temperamento infantil para bem e mal',
        'teksto': (
            'As pessoas do número de motivação 3 são pessoas muito queridas, que gostam de estar sempre rodeadas por '
            'aqueles que amam, compartilhar a felicidade, o amor e boas energias. Têm talento nato para diversas '
            'áreas, especialmente para escrita, canto e poesia. Conseguem canalizar os seus sentimentos de forma '
            'artística e criativa de maneira incrível. São pessoas muito confiáveis em todos os quesitos. São '
            'namoradoras, adoram namorar e são muito fiéis ao sentimento e ao parceiro, mesmo que os namoros não '
            'sejam longos. Adoram receber atenção e dar atenção aos outros. São bem responsáveis com seus '
            'compromissos e deveres, sabem que devem usar a sua imaginação e inspiração para trabalhar bem e auxiliar '
            'os outros, e gostam de fazer disso a sua filosofia de vida. Procuram a felicidade e a encontram ao deixar '
            'os outros felizes.'
        ),
    },
    4: {
        'titolo': 'Número 4 – Confiável, previsível; busca relações estáveis e sólidas, mantém tradições',
        'teksto': (
            'Quem possui o número de motivação na casa número 4 gosta de estabilidade, segurança e organização. São '
            'pessoas muito determinadas, qualidade que deverá lhes trazer sucesso profissional. Gostam de tudo muito '
            'bem organizado e estabelecido, por isso mudanças repentinas e de última hora as incomodam. Gostam da '
            'rotina, pois ela lhes traz segurança. São perfeccionistas e sistemáticas, adoram analisar com cuidado e '
            'lógica qualquer questão, sempre atentas aos detalhes. Seu ideal é ser seguro, firme e estável como uma '
            'rocha. São pessoas muito fiéis e caseiras; com a família e com os subordinados no trabalho podem ser '
            'demasiado rígidas e disciplinadoras. A honestidade é uma grande virtude sua.'
        ),
    },
    5: {
        'titolo': 'Número 5 – Sensual, imprevisível, busca novidade e aventura, reage às tradições',
        'teksto': (
            'Quem tem o número de motivação 5 tem em sua alma o desejo de liberdade. Adora novas experiências, '
            'mudanças, a excitação do novo, correr riscos e aprender coisas novas. É uma pessoa extremamente flexível '
            'e se adapta bem em qualquer situação. Adora a adrenalina do desconhecido, ama conhecer lugares novos, '
            'especialmente se eles forem exóticos e distantes. As viagens são um desejo constante de sua alma, por '
            'considerá-las educativas e ampliadoras de horizontes. É uma pessoa com mente afiada, pensamento rápido e '
            'aptidão nata para as palavras. Um excelente comunicador e uma pessoa com uma imaginação muito fértil. '
            'Gosta da variedade, evita o "mais do mesmo" e seguir caminhos seguros; gosta de sair da zona de '
            'conforto. É um entusiasta, intuitivo e sensual. Atividades rotineiras o deixam aborrecido e entediado, '
            'e detesta qualquer tipo de mesquinharia.'
        ),
    },
    6: {
        'titolo': 'Número 6 – Valoriza a família, emotivo, ciumento, apaixonado e parcial',
        'teksto': (
            'Quem tem o número da alma 6 é alguém que preza muito pela harmonia familiar. Adora a companhia da sua '
            'família e dar conforto (e, se possível, luxo) a eles. Ver a sua família feliz é algo que lhe dá muita '
            'motivação. Tem um desejo muito forte em ajudar os outros e costuma até colocar as necessidades daqueles '
            'que ama em prioridade. É uma pessoa muito leal e honesta, não gosta de julgar os outros. Muito '
            'atencioso, gosta de ouvir a todos e dar conselhos, pois é muito compreensivo e afetuoso. É preciso '
            'evitar que o seu cuidado com a família e com as outras pessoas seja tão grande que não os deixe ter '
            'opinião própria ou expressar ideais de vida diferentes do seu. O seu desejo de proteção é tão grande que '
            'às vezes os sufoca e faz com que eles não consigam ter independência em relação a você.'
        ),
    },
    7: {
        'titolo': 'Número 7 – Valoriza o intelecto, racional, precisa de certo isolamento, busca o espiritual',
        'teksto': (
            'As pessoas de alma 7 são muito tranquilas e reservadas, apreciam o estudo e o conhecimento, e são '
            'naturalmente caladas e introspectivas. São sensíveis, refinadas e normalmente muito intuitivas. '
            'Ambientes barulhentos e discussões as deixam muito irritadas; gostam de espaços pacíficos e calmos. Por '
            'serem muito reservadas, não têm urgência em estabelecer um relacionamento amoroso, gostam de estar '
            'sozinhas e podem permanecer solteiras por toda a vida sem se incomodar com isso. Evitam relacionamentos '
            'que conduzam ao casamento, pois gostam de preservar a sua individualidade. Apreciam a filosofia, a '
            'intelectualidade e a ordem mística mais elevada da humanidade. Possuem natureza calma e, apesar de não '
            'gostarem de demonstrar os seus sentimentos, são bastante emotivas.'
        ),
    },
    8: {
        'titolo': 'Número 8 – Pragmático, justo, objetivo, parece dominar, mas é ultrassensível',
        'teksto': (
            'As pessoas de alma 8 são movidas pela ambição. Sonham grande, querem ter sucesso financeiro, riqueza, '
            'conforto e poder pessoal. Sonham em ser respeitadas e buscam isso com muita determinação. Querem se '
            'destacar na multidão e ser lembradas pelos seus feitos. Têm faro apurado para os negócios e grande '
            'espírito de liderança. São muito apegadas aos detalhes e detestam a rotina. Apesar de sua ambição '
            'material ser muito grande, são ligadas também às questões espirituais e buscam o equilíbrio entre os '
            'dois planos.'
        ),
    },
    9: {
        'titolo': 'Número 9 – Energia extrema, ânsia, precisa de movimento e grandiosidade',
        'teksto': (
            'A palavra-chave das pessoas de motivação número 9 é a intuição. São extremamente sensíveis, imaginativas '
            'e conseguem pensar e compreender conceitos abstratos e invisíveis com facilidade. São compassivas e '
            'generosas, gentis e clementes. Precisam receber muito amor e dar muito amor; sua felicidade se baseia '
            'nessa troca. Possuem consciência expansiva e dedicada à evolução da humanidade. Desejam o entendimento '
            'universal, querem servir o mundo e atrair a bondade para o planeta. Sua maior satisfação é saber que '
            'foram úteis para o avanço da humanidade, nem que seja só um pouquinho. Esforçam-se muito para fazer do '
            'mundo um local melhor para se viver. São perfeccionistas natas, até demais. Desejam ter recursos para '
            'aliviar imediatamente o sofrimento de outra pessoa, quer seja econômico, físico ou psicológico.'
        ),
    },
    11: {
        'titolo': 'Número 11 – Voltado ao transcendental, precisa se sentir compreendido, o que é raro',
        'teksto': (
            'As pessoas do número de motivação 11 são altamente espiritualizadas (e isso não tem relação com a '
            'religião). São idealistas, pacificadoras e gostam de ajudar sem esperar nada em troca. Procuram '
            'estabelecer a paz e a harmonia onde quer que vão. São uma "alma velha", que está neste caminho espiritual '
            'há muito tempo e tem grande conhecimento acumulado. Por isso, vieram ao mundo para oferecer a luz, '
            'possuem intuição muito elevada e sensibilidade extrema. Possuem coragem incrível para enfrentar qualquer '
            'situação, pois sua alma já viveu de tudo um pouco. Apreciam coisas refinadas e sofisticadas.'
        ),
    },
    22: {
        'titolo': 'Número 22 – Voltado à realização do impossível, emocionalmente delicado apesar de resistente',
        'teksto': (
            'O número de motivação 22 é aquele que possui maior vibração entre todos os outros. São pessoas elevadas '
            'e evoluídas. Possuem como ninguém paciência, diplomacia, cooperação, otimismo e sabedoria para lidar com '
            'as coisas materiais. Buscam um motivo nobre para estar na terra, para canalizar todo o poder que possuem. '
            'Têm desejo por poder material e, para isso, têm grande capacidade administrativa, mas seu desejo não é '
            'egoísta: querem modificar o mundo para dar melhores condições materiais a todos. Têm fortes habilidades '
            'diplomáticas e organizacionais e, por isso, sabem lidar muito bem com projetos e assuntos difíceis e/ou '
            'delicados. Quando encontram alguém ou algum obstáculo que as afasta de seu objetivo nobre, podem se '
            'tornar grosseiras.'
        ),
    },
}

PRISKRIBOJ_PERSONECO = {
    1: {
        'titolo': 'Número 1 – Arrogante, pose de líder, o que direciona',
        'paragrafoj': (
            'Você transmite a imagem de liderança, dinamismo e independência.',
            'Sua autoconfiança indica a capacidade de enfrentar as dificuldades e transpor os obstáculos que surgirem '
            'em seu caminho com certa facilidade. As pessoas vão procurá-la para tocar projetos e empreendimentos '
            'onde suas qualidades sejam essenciais.',
            'Os outros acreditam em sua capacidade para assumir e tomar conta com eficiência de qualquer situação.',
            'Essa forma original de enfrentar os problemas causa bastante admiração nas pessoas que estão à sua volta.',
            'Para aproveitar o lado positivo do seu número, é necessário que a mente esteja concentrada em um '
            'objetivo único: conseguir um resultado satisfatório em um curto espaço de tempo.',
            'Aja com bastante equilíbrio para ganhar a confiança e o apoio de seus comandados.',
            'Assim, será uma líder e empreendedora de sucesso.',
        ),
        'fontoj': FONTO_PERSONECO,
    },
    2: {
        'titolo': 'Número 2 – Discreto, reflete o ambiente em que se encontra',
        'paragrafoj': (
            'Transmite uma imagem de pessoa prestativa e não costuma causar transtornos nos relacionamentos em casa '
            'ou no trabalho.',
            'As pessoas a veem como liberal e simpática. Os que estão ao seu redor são atraídos por suas qualidades '
            'inspiradoras.',
            'Não gosta de ocupar cargo de liderança e ser o centro das atenções.',
            'Prefere agir nos bastidores, mas nem por isso deixa de ser brilhante.',
            'Costuma preocupar-se com a maneira com que os outros a veem e isso, às vezes, pode prejudicar um pouco o '
            'seu rendimento.',
            'Não é mandona e consegue colocar suas ideias sem demonstrar autoritarismo.',
            'A persuasão é uma qualidade marcante.',
            'Tem a capacidade de dizer sempre a coisa certa no momento certo, deixando as pessoas sempre à vontade.',
            'Colabora para um melhor entendimento entre os diversos grupos com os quais se relaciona, já que é '
            'condescendente.',
            'Tem um espírito de cooperação que é apreciado pelos colegas.',
        ),
        'fontoj': FONTO_PERSONECO,
    },
    3: {
        'titolo': 'Número 3 – Comunicativo e simpático, às vezes um tanto exibido',
        'paragrafoj': (
            'Você transborda em alegria, afeto e otimismo.',
            'Estas qualidades acabam projetando a imagem de uma pessoa muito popular no seu círculo de amizades.',
            'Não perde um agito por nada, principalmente aqueles em que pode demonstrar o seu talento artístico, a '
            'sua imaginação e a sua criatividade.',
            'Uma festinha é sempre bem-vinda para você.',
            'Tem espírito comunicativo e um charme especial, que parece usar para conseguir o que quer.',
            'Transmite descontração e um ótimo senso de humor.',
            'Parece sempre jovem, não importa a idade que tenha.',
            'Toda essa animação contagia seus colegas, que acabam apreciando sua companhia.',
            'Tem uma mente fértil em ideias e está sempre aberta para novos conceitos, o que é muito bom, '
            'principalmente nos negócios.',
            'Mesmo nas situações mais complicadas, consegue vislumbrar um lado positivo, contagiando, inclusive, as '
            'pessoas que estão à sua volta.',
            'Isso acaba aumentando a produtividade e abrindo as portas para você.',
            'Procura, ainda, tirar lições das situações menos favoráveis.',
        ),
        'fontoj': FONTO_PERSONECO,
    },
    4: {
        'titolo': 'Número 4 – Transmite confiança e seriedade à primeira vista',
        'paragrafoj': (
            'A aparência é de alguém em quem se pode confiar e que é muito produtiva.',
            'Não admite superficialidade, desonestidade e covardia.',
            'É vista como uma pessoa muito eficiente e que norteia seus atos tendo como diretriz a prudência.',
            'O senso organizacional contribui para uma impressão ainda mais positiva a seu respeito.',
            'Não se deixa envolver facilmente, principalmente se as propostas se mostrarem levianas e sedutoras '
            'demais.',
            'Ninguém a faz de boba.',
            'Aparenta estabilidade, como se tivesse seu caminho delineado.',
            'É bastante pontual e procura cumprir todos os compromissos assumidos, o que contribui para uma reputação '
            'de ser leal e responsável: você sempre termina o que começa.',
        ),
        'fontoj': FONTO_PERSONECO,
    },
    5: {
        'titolo': 'Número 5 – Rebelde, irônico, atraente, provocativo',
        'paragrafoj': (
            'Você aparenta ser uma pessoa curiosa e impaciente.',
            'Está metida em um monte de coisas ao mesmo tempo, principalmente quando o assunto é negócio. O espírito '
            'aventureiro da adolescência se transforma em dinamismo quando atinge a fase adulta.',
            'As pessoas a acham excitante e, muitas vezes, imprevisível.',
            'Não gosta da rotina; por isso, procura sempre inovar e fazer coisas diferentes.',
            'A versatilidade acaba sendo uma qualidade em evidência.',
            'Aceita assumir os riscos de uma situação mais complexa.',
            'Sente necessidade de manter as coisas funcionando e as pessoas pensando.',
            'Atrai os que estão à sua volta com o seu magnetismo, a sua vitalidade e o seu senso prático.',
            'Não vive do passado e nem fica criando expectativas com relação ao futuro.',
        ),
        'fontoj': FONTO_PERSONECO,
    },
    6: {
        'titolo': 'Número 6 – Familiaridade e hospitalidade',
        'paragrafoj': (
            'Desde criança, transmite uma imagem de afetuosidade, beleza, harmonia e serenidade.',
            'Dá a impressão de que é um porto seguro no mar das tormentas da vida.',
            'Demonstra um espírito bondoso e está sempre pronta a ajudar quem necessita da sua atenção e de seus '
            'conselhos.',
            'Odeia a mentira e a injustiça; portanto, mantém uma constante luta para buscar a verdade e a justiça.',
            'Não aceita a companhia de pessoas que não agem de acordo com as suas convicções.',
            'Seu comportamento está acima de qualquer suspeita.',
            'As pessoas a veem como um exemplo de honestidade e confiabilidade.',
            'É equilibrada, procurando agir sempre com imparcialidade. Graças a esse estilo de vida, dificilmente '
            'tira conclusões precipitadas sobre os outros.',
            'Dá valor ao lar e à família.',
            'No casamento, é superdedicada.',
            'Também é uma excelente anfitriã.',
        ),
        'fontoj': FONTO_PERSONECO,
    },
    7: {
        'titolo': 'Número 7 – Frio e distante, transmite inteligência',
        'paragrafoj': (
            'Demonstra, desde a infância, uma vocação para desenvolver trabalhos intelectuais.',
            'Por outro lado, não é muito atraída por atividades desgastantes fisicamente.',
            'Na fase adulta, parece manter a vida sob controle.',
            'Passa a impressão de ser uma pessoa inteligente, com intuição aguçada.',
            'Valoriza o lado espiritual.',
            'Deus tem uma importância significativa na sua vida.',
            'Parece ser solitária, absorvida pelos pensamentos íntimos.',
            'Veste-se com um toque de classe e tem uma aparência distinta e refinada.',
            'Não gosta de intimidades e muito menos de brincadeiras fora de hora.',
            'A vida pessoal é mantida em sigilo.',
            'Ganhar sua confiança não é fácil, já que não costuma contar seus segredos para qualquer um.',
            'É atraída por atividades excêntricas que exijam concentração.',
        ),
        'fontoj': FONTO_PERSONECO,
    },
    8: {
        'titolo': 'Número 8 – Senso de justiça e objetividade que transparece logo',
        'paragrafoj': (
            'É uma pessoa prestativa e trabalhadora.',
            'Cuida com muito carinho das suas coisas.',
            'Desde criança, dá valor ao dinheiro e não sai gastando por aí desordenadamente.',
            'Gosta de projetos ambiciosos, que ofereçam a possibilidade de atingir rapidamente a independência '
            'profissional e financeira.',
            'Está sempre pronta para entrar de cabeça em toda atividade de que se propõe a participar, seja '
            'profissional ou assistencial.',
            'Em ocasiões de calamidade, é a primeira a oferecer ajuda.',
            'Vive muito ocupada, mas se alguém precisar de um favor, está sempre pronta para ajudar.',
            'Aparenta ser bem-sucedida e se preocupa em causar boa impressão logo de cara.',
            'Apesar de usar bem o dinheiro, não economiza quando o assunto é qualidade.',
            'Nada de artigos baratos ou de liquidações.',
            'Faz questão de andar sempre na moda, de preferência com roupas e acessórios de marcas famosas.',
        ),
        'fontoj': FONTO_PERSONECO,
    },
    9: {
        'titolo': 'Número 9 – Ansioso e impaciente, mas se dá bem com todo tipo de pessoa',
        'paragrafoj': (
            'Vive preocupada com o próximo.',
            'No jardim da infância, já dividia seu lanche com os colegas e costumava doar os brinquedos ou as roupas '
            'que não usava mais para os necessitados.',
            'Geralmente, está ligada a profissões onde pode ajudar os outros, como medicina, enfermagem ou assistência '
            'social.',
            'Parece ter uma energia interminável quando participa de programas assistenciais.',
            'Também gosta de atividades rentáveis para que tenha condições de construir um mundo melhor.',
            'Aparenta ter um talento especial e um desejo ímpar de ajudar os outros.',
            'Está à vontade em todos os ambientes.',
            'Em hipótese alguma faz isso com segundas intenções ou em troca de certos favorecimentos.',
            'Outra qualidade positiva: não tem nenhum tipo de preconceito, seja ele racial, religioso ou sexual.',
        ),
        'fontoj': FONTO_PERSONECO,
    },
    11: {
        'titolo': 'Número 11 – Ar de mistério e parece inatingível ou incompreensível',
        'paragrafoj': (
            'Você parece ser uma pessoa amável e despretensiosa. Externa suavidade e calor, e as pessoas veem em '
            'você um porto tranquilo e seguro. Elas se sentem atraídas por você, pois, entre outras razões, sua '
            'aparência é acolhedora e sensível. Suas roupas são limpas e bem cuidadas. Deveria usar roupas '
            'confortáveis, leves e despojadas. Evite as lisas e inexpressivas. Faça um esforço para ter uma aparência '
            'um pouco mais ousada e excitante, o que permitirá um equilíbrio.',
        ),
        'fontoj': FONTOJ_PERSONECO_MAJSTRAJ,
    },
    22: {
        'titolo': 'Número 22 – Alguém pronto para as mais difíceis empreitadas',
        'paragrafoj': (
            'Você irradia segurança e consistência. As pessoas confiam em você e se sentem seguras com seu '
            'julgamento. Aos olhos do próximo, você é a pedra fundamental de um negócio e todos confiam que fará seu '
            'trabalho de modo eficiente e hábil. Força e respeitabilidade são características suas. Tende a vestir-se '
            'de maneira prática, preocupando-se principalmente com convenções, durabilidade e preço. Apresenta-se '
            'como alguém que valoriza a correção, o controle e a precisão.',
        ),
        'fontoj': FONTOJ_PERSONECO_MAJSTRAJ,
    },
}


def normaligi_nomon(teksto: str) -> str:
# Remove acentos, converte ç em c e mantém apenas letras de a a z.
    sen_akcento = unicodedata.normalize('NFKD', teksto.lower())
    return ''.join(signo for signo in sen_akcento if signo in PITAGORA_TABELO)


def redukti_nombron(totalo: int) -> int:
# Reduz o total somando seus dígitos até restar 1 dígito ou um número mestre (11, 22).
    while totalo > 9 and totalo not in MAJSTRAJ_NOMBROJ:
        totalo = sum(int(cifero) for cifero in str(totalo))
    return totalo


def kalkuli_nombron(pura_nomo: str, filtrilo: frozenset | None = None) -> int:
# Calcula o valor numerológico pitagórico do nome normalizado.
    if filtrilo is None:
        elektitaj_literoj = pura_nomo
    else:
        elektitaj_literoj = (litero for litero in pura_nomo if litero in filtrilo)
    totalo = sum(PITAGORA_TABELO[litero] for litero in elektitaj_literoj)
    return redukti_nombron(totalo)


def presi_titolon(titolo: str) -> None:
# Imprime um cabeçalho centralizado em maiúsculas.
    print(f'\n{titolo.upper():^{KOLUMNOJ}}\n')


def presi_tekston(teksto: str) -> None:
# Imprime um parágrafo ajustado à largura do terminal.
    print(textwrap.fill(teksto, width=KOLUMNOJ))


def presi_fontojn(fontoj: tuple[str, ...]) -> None:
# Imprime as fontes formatadas no singular ou plural.
    etikedo = 'Fonte: ' if len(fontoj) == 1 else 'Fontes: '
    spacoj = ' ' * len(etikedo)
    print(f'\n{etikedo}{fontoj[0]}')
    for fonto in fontoj[1:]:
        print(f'{spacoj}{fonto}')


def montri_esprimon(nombro: int) -> None:
# Exibe a interpretação do número de expressão (nome completo).
    priskribo = PRISKRIBOJ_ESPRIMO.get(nombro)
    if priskribo is None:
        print(f'\nNão há interpretação cadastrada para o número de expressão {nombro}.')
        return

    presi_titolon(priskribo['titolo'])
    presi_tekston(priskribo['enkonduko'])

    for sekcio_titolo, sekcio_teksto in priskribo['sekcioj']:
        presi_titolon(sekcio_titolo)
        presi_tekston(sekcio_teksto)

    presi_titolon('COMPATÍVEL COM:')
    for linio in priskribo['kongrueco']:
        print(linio)

    presi_fontojn(priskribo['fontoj'])


def montri_motivigon(nombro: int) -> None:
# Exibe a interpretação do número de motivação (vogais).
    if nombro == 0:
        print('\nSEU NOME NÃO TEM VOGAIS?')
        return

    priskribo = PRISKRIBOJ_MOTIVIGO.get(nombro)
    if priskribo is None:
        print(f'\nNão há interpretação cadastrada para o número de motivação {nombro}.')
        return

    presi_titolon('NÚMERO DE MOTIVAÇÃO:')
    presi_tekston(ENKONDUKO_MOTIVIGO)
    presi_titolon(priskribo['titolo'])
    presi_tekston(priskribo['teksto'])
    presi_fontojn(FONTOJ_MOTIVIGO)


def montri_personecon(nombro: int) -> None:
# Exibe a interpretação do número da personalidade (consoantes).
    if nombro == 0:
        print('\nSEU NOME NÃO TEM CONSOANTES.')
        return

    priskribo = PRISKRIBOJ_PERSONECO.get(nombro)
    if priskribo is None:
        print(f'\nNão há interpretação cadastrada para o número da personalidade {nombro}.')
        return

    presi_titolon('NÚMERO DA PERSONALIDADE:')
    presi_tekston(ENKONDUKO_PERSONECO)
    presi_titolon(priskribo['titolo'])
    for paragrafo in priskribo['paragrafoj']:
        presi_tekston(paragrafo)
    presi_fontojn(priskribo['fontoj'])


def montri_kapon() -> None:
# Exibe o cabeçalho inicial do programa.
    print(f"{'   NUMEROLOGIC   ':=^{KOLUMNOJ}}")
    print('Numerologic 2.0 (Nov 27 2026, 12:14)')
    print('Digite "help", "credits" ou "license" para mais informações. Digite "exit" para sair.')


def ruli() -> None:
# Executa o loop interativo principal do Numerologic.
    montri_kapon()
    ripeti = True

    while ripeti:
        enigo = input('\nNome completo: ').strip()
        komando = enigo.lower()

        if komando == 'license':
            print('NUMEROLOGIC is under GPLv3.')
        elif komando == 'credits':
            print("Tauan Queiroz.\nContact: tauan3@gmail.com\nI'm sorry for anything.")
        elif komando == 'help':
            print(
                'Digite seu nome completo para ler seu significado numerológico '
                'ou digite "exit" para sair.'
            )
        elif komando == 'exit':
            ripeti = False
        else:
            pura_nomo = normaligi_nomon(enigo)
            if not pura_nomo:
                print('Por favor, digite um nome válido (contendo letras) ou digite "exit" para sair.')
            else:
                esprimo = kalkuli_nombron(pura_nomo)
                motivigo = kalkuli_nombron(pura_nomo, VOKALOJ)
                personeco = kalkuli_nombron(pura_nomo, KONSONANTOJ)

                print(f'\nO número referente ao seu nome é: {esprimo}.')
                montri_esprimon(esprimo)
                montri_motivigon(motivigo)
                montri_personecon(personeco)


if __name__ == '__main__':
    ruli()