# -*- coding: utf-8 -*-
"""Content for the seniors guides. Edit wording HERE, then run
`python3 scripts/build_articles.py`. Bodies are small HTML fragments.
Rules: calm and practical, no fear-based claims, no invented statistics,
clients, results or prices."""

GBP = "https://maps.app.goo.gl/jvr3enQQw4oqWzR59"

ARTICLES = [
 {
  "id": "safe",
  "en": dict(
    slug="is-ai-safe-for-seniors",
    title="Is AI Safe for Seniors? Honest Limits and Good Habits",
    desc="Is ChatGPT safe for seniors? A calm look at what AI can and can't do, what never to share, and five habits that keep you in control.",
    h1="Is AI safe for seniors?",
    intro="It can be, with good habits. No AI tool is risk-free, and none can promise to spot a scam for you. What helps most is knowing the limits and keeping a few simple routines.",
    body="""
<h2>What AI is good at</h2>
<p>Tools like ChatGPT can explain a topic in plain language, help you word an email, suggest questions to ask a doctor's office or a bank, or walk you through a setting on your phone. Think of it as a patient helper that is always available.</p>
<h2>Where it can let you down</h2>
<ul>
<li><strong>It can be wrong.</strong> An AI answer can sound confident and still contain mistakes, especially about recent events, prices, hours, laws or health.</li>
<li><strong>It does not know you.</strong> It cannot see your accounts and cannot tell whether a message you received is real.</li>
<li><strong>It is not a professional.</strong> For medical, legal or money decisions, use it to prepare your questions, then ask a qualified person.</li>
</ul>
<h2>What not to share</h2>
<p>Treat a chat like a conversation in a public place. Do not type passwords, banking details, card numbers, your social insurance number or other identity numbers. Check the app's privacy settings, including whether your chats can be used to improve the service.</p>
<h2>Five habits that keep you in control</h2>
<ol>
<li>Pause before you act on any message that asks for money, a code or a password, whoever it seems to come from.</li>
<li>Contact the company or person yourself, using a phone number or website you already trust, not the one in the message.</li>
<li>Check anything important in a second place before relying on it.</li>
<li>Keep your software up to date and use a different password for each account.</li>
<li>Ask someone you trust when something feels off. There is no such thing as a silly question.</li>
</ol>
<h2>Learning with someone beside you</h2>
<p>Many people feel more at ease trying these tools with a patient person next to them, on their own device, at their own pace. That is what AI with Robert for Seniors offers, at home or online, in English and French.</p>
""",
    cta="Want to try it with someone beside you? Call or email to book your first lesson.",
    related=["expect", "vs", "glossary"],
    faq=[("Is ChatGPT safe for seniors to use?", "It can be, with good habits. No AI tool is risk-free, and none can guarantee it will spot a scam. Avoid sharing passwords, banking details or identity numbers, and check important answers in a second place."),
         ("What should seniors never tell an AI chatbot?", "Passwords, banking and card details, and identity numbers such as a social insurance number. Treat a chat like a conversation in a public place.")],
  ),
  "fr": dict(
    slug="lia-est-elle-securitaire-pour-les-aines",
    title="L’IA est-elle sécuritaire pour les aînés? Limites et bonnes habitudes",
    desc="ChatGPT est-il sécuritaire pour les aînés? Ses limites, ce qu’il ne faut jamais partager et cinq bonnes habitudes pour garder le contrôle.",
    h1="L’IA est-elle sécuritaire pour les aînés?",
    intro="Elle peut l’être, avec de bonnes habitudes. Aucun outil d’IA n’est sans risque, et aucun ne peut promettre de repérer une arnaque à votre place. Ce qui aide le plus, c’est de connaître ses limites et de garder quelques routines simples.",
    body="""
<h2>Ce que l’IA fait bien</h2>
<p>Des outils comme ChatGPT peuvent expliquer un sujet en langage simple, vous aider à rédiger un courriel, suggérer des questions à poser à une clinique ou à une banque, ou vous guider dans un réglage de votre téléphone. Voyez-le comme un assistant patient, toujours disponible.</p>
<h2>Là où elle peut vous décevoir</h2>
<ul>
<li><strong>Elle peut se tromper.</strong> Une réponse d’IA peut sembler sûre d’elle et contenir des erreurs, surtout au sujet d’événements récents, de prix, d’horaires, de lois ou de santé.</li>
<li><strong>Elle ne vous connaît pas.</strong> Elle ne voit pas vos comptes et ne peut pas dire si un message reçu est authentique.</li>
<li><strong>Elle n’est pas une professionnelle.</strong> Pour une décision médicale, juridique ou financière, servez-vous-en pour préparer vos questions, puis consultez une personne qualifiée.</li>
</ul>
<h2>Ce qu’il ne faut pas partager</h2>
<p>Considérez une conversation comme un échange dans un lieu public. Ne tapez ni mots de passe, ni renseignements bancaires, ni numéros de carte, ni numéro d’assurance sociale ou autre numéro d’identité. Vérifiez les paramètres de confidentialité de l’application, y compris si vos conversations peuvent servir à améliorer le service.</p>
<h2>Cinq habitudes pour garder le contrôle</h2>
<ol>
<li>Faites une pause avant d’agir sur un message qui réclame de l’argent, un code ou un mot de passe, peu importe l’expéditeur apparent.</li>
<li>Communiquez vous-même avec l’entreprise ou la personne, à un numéro ou sur un site que vous connaissez déjà, et non ceux du message.</li>
<li>Vérifiez toute information importante à une deuxième source avant de vous y fier.</li>
<li>Gardez vos logiciels à jour et utilisez un mot de passe différent pour chaque compte.</li>
<li>Demandez à une personne de confiance quand quelque chose vous semble étrange. Il n’y a pas de question bête.</li>
</ol>
<h2>Apprendre avec quelqu’un à vos côtés</h2>
<p>Beaucoup de gens se sentent plus à l’aise d’essayer ces outils avec une personne patiente à côté d’eux, sur leur propre appareil, à leur rythme. C’est ce qu’offre AI with Robert pour aînés, à domicile ou en ligne, en français et en anglais.</p>
""",
    cta="Envie d’essayer avec quelqu’un à vos côtés? Appelez ou écrivez pour réserver votre première leçon.",
    related=["expect", "vs", "glossary"],
    faq=[("ChatGPT est-il sécuritaire pour les aînés?", "Il peut l’être, avec de bonnes habitudes. Aucun outil d’IA n’est sans risque, et aucun ne peut garantir qu’il repérera une arnaque. Évitez de partager mots de passe, renseignements bancaires ou numéros d’identité, et vérifiez les réponses importantes à une deuxième source."),
         ("Que ne faut-il jamais dire à un robot conversationnel?", "Les mots de passe, les renseignements bancaires et de carte, et les numéros d’identité comme le numéro d’assurance sociale. Considérez une conversation comme un échange dans un lieu public.")],
  ),
 },
 {
  "id": "expect",
  "en": dict(
    slug="what-to-expect-private-ai-tutor",
    title="What to Expect From a Private AI Tutor for Seniors",
    desc="Thinking about a private AI tutor? Here is how a first session works: your goals, your own device, your pace, and no jargon.",
    h1="What to expect from a private AI tutor",
    intro="If you or a parent are curious about AI but unsure where to start, a private tutor can make the first steps feel easy. Here is what a typical start looks like.",
    body="""
<h2>It starts with a conversation</h2>
<p>Before touching a device, we talk about what you would like to do: write emails, understand what ChatGPT is, feel safer online, or video call family. Your goals decide what we cover.</p>
<h2>Your own device, your own pace</h2>
<p>Lessons are one-on-one and can take place at home or online. If you have a phone, tablet or computer, we use it, so what you learn works on the device you will actually use. There is no rush, and we repeat things as often as you like.</p>
<h2>Plain language, no jargon</h2>
<p>Technical words are explained when they come up, or avoided. Questions are always welcome, including the ones you think are basic.</p>
<h2>Practice on things that matter to you</h2>
<p>We practise with real examples: a message to a grandchild, a question about an appointment, a recipe, a trip. You leave a session having done something, not just having watched it.</p>
<h2>Honest about the limits</h2>
<p>You will hear plainly what AI can and cannot do, why answers should be double-checked, and which information never to share. No tool or tutor can guarantee protection from every scam; good habits are what help most.</p>
<h2>Small groups are available too</h2>
<p>Some people prefer to learn alongside a friend or neighbour. Small group sessions are typically two to four people, six at most.</p>
<h2>How to begin</h2>
<p>The first step is to get in touch: call or email to book your first lesson or to ask a question. We talk about what you want to learn, how you prefer to learn, and whether a session at home or online suits you better. There is no obligation.</p>
""",
    cta="Ready to talk it through? Call or email to book your first lesson.",
    related=["safe", "vs", "glossary"],
    faq=[("How does a first AI tutoring session work for a senior?", "It starts with a conversation about your goals. Lessons are one-on-one, on your own device and at your own pace, in plain language, practising on things that matter to you."),
         ("Can seniors learn AI in a small group?", "Yes. Small group sessions are typically two to four people, six at most.")],
  ),
  "fr": dict(
    slug="ce-quon-apprend-avec-un-tuteur-prive-en-ia",
    title="À quoi s’attendre avec un tuteur privé en IA pour aînés",
    desc="Un tuteur privé en IA vous intrigue? Voici comment se déroule une première séance : vos objectifs, votre appareil, votre rythme, sans jargon.",
    h1="À quoi s’attendre avec un tuteur privé en IA",
    intro="Si vous ou un parent êtes curieux de l’IA sans savoir par où commencer, un tuteur privé peut rendre les premiers pas faciles. Voici à quoi ressemble un début typique.",
    body="""
<h2>Tout commence par une conversation</h2>
<p>Avant de toucher à un appareil, nous parlons de ce que vous aimeriez faire : écrire des courriels, comprendre ce qu’est ChatGPT, vous sentir plus en sécurité en ligne ou faire des appels vidéo avec la famille. Vos objectifs décident du contenu.</p>
<h2>Votre appareil, votre rythme</h2>
<p>Les leçons sont individuelles et peuvent avoir lieu à domicile ou en ligne. Si vous avez un téléphone, une tablette ou un ordinateur, nous l’utilisons, afin que ce que vous apprenez fonctionne sur l’appareil dont vous vous servirez vraiment. Rien ne presse, et nous répétons autant de fois que vous le souhaitez.</p>
<h2>Un langage simple, sans jargon</h2>
<p>Les termes techniques sont expliqués au fur et à mesure, ou évités. Les questions sont toujours bienvenues, même celles qui vous semblent de base.</p>
<h2>De la pratique sur ce qui compte pour vous</h2>
<p>Nous pratiquons avec des exemples concrets : un message à un petit-enfant, une question sur un rendez-vous, une recette, un voyage. Vous repartez après avoir fait quelque chose, pas seulement après avoir regardé.</p>
<h2>Honnête sur les limites</h2>
<p>On vous explique simplement ce que l’IA peut et ne peut pas faire, pourquoi il faut vérifier les réponses et quelles informations ne jamais partager. Aucun outil ni tuteur ne peut garantir une protection contre toutes les arnaques; de bonnes habitudes sont ce qui aide le plus.</p>
<h2>Les petits groupes sont aussi possibles</h2>
<p>Certaines personnes préfèrent apprendre avec une amie ou un voisin. Les séances en petit groupe réunissent généralement de deux à quatre personnes, six au maximum.</p>
<h2>Comment commencer</h2>
<p>La première étape est de prendre contact : appelez ou écrivez pour réserver votre première leçon ou pour poser une question. Nous parlons de ce que vous voulez apprendre, de votre façon d’apprendre et de ce qui vous convient le mieux, une séance à domicile ou en ligne. Aucun engagement.</p>
""",
    cta="Prêt à en discuter? Appelez ou écrivez pour réserver votre première leçon.",
    related=["safe", "vs", "glossary"],
    faq=[("Comment se déroule une première séance avec un tuteur en IA?", "Elle commence par une conversation sur vos objectifs. Les leçons sont individuelles, sur votre propre appareil et à votre rythme, en langage simple, avec de la pratique sur ce qui compte pour vous."),
         ("Peut-on apprendre l’IA en petit groupe?", "Oui. Les séances en petit groupe réunissent généralement de deux à quatre personnes, six au maximum.")],
  ),
 },
 {
  "id": "vs",
  "en": dict(
    slug="chatgpt-vs-google",
    title="ChatGPT vs Google: Which One Should You Use?",
    desc="ChatGPT or Google? A simple guide for seniors on how they differ, when each helps most, and why to double-check important answers.",
    h1="ChatGPT vs Google: how they differ",
    intro="Both help you find answers, but they work very differently. Knowing the difference tells you which one to reach for.",
    body="""
<h2>Google points you to sources</h2>
<p>A search engine like Google shows a list of websites that match your words. You open the pages and judge them yourself. It is a good choice for current facts such as opening hours, news, prices, addresses and official information, because you can see where the answer comes from.</p>
<h2>ChatGPT writes an answer for you</h2>
<p>ChatGPT is a conversation. You ask in everyday words and it writes a reply, and you can keep asking follow-up questions, such as "say that more simply" or "give me an example". It is a good choice for explaining a topic, drafting a message, or brainstorming ideas.</p>
<h2>Both can mislead, in different ways</h2>
<ul>
<li>With a search, some results are ads or low-quality pages. Look at who published the page.</li>
<li>With ChatGPT, an answer can sound sure and still be wrong, and it may not tell you where it came from.</li>
<li>Search engines now often show an AI-written summary at the top of results. Treat it the same way: useful, but worth checking.</li>
</ul>
<h2>A simple rule of thumb</h2>
<ul>
<li><strong>Need a fact that can change</strong> (hours, prices, news, rules)? Start with a search and open an official source.</li>
<li><strong>Need to understand or write something?</strong> Try ChatGPT, then check anything important.</li>
<li><strong>Anything about health, money or the law?</strong> Use either to prepare your questions, then ask a qualified person.</li>
</ul>
<h2>Try both side by side</h2>
<p>The easiest way to feel the difference is to ask the same question in both and compare. In a session we do that together, using questions from your own day.</p>
""",
    cta="Want to try both with a patient guide? Call or email to book your first lesson.",
    related=["safe", "expect", "glossary"],
    faq=[("What is the difference between ChatGPT and Google?", "Google shows a list of websites so you can judge the sources yourself. ChatGPT writes a conversational answer and can explain, draft and brainstorm, but its answers can be wrong and should be checked."),
         ("Should seniors use ChatGPT or Google?", "For facts that change, such as hours, prices and news, start with a search and open an official source. For explaining or writing something, ChatGPT can help, but check anything important.")],
  ),
  "fr": dict(
    slug="chatgpt-ou-google",
    title="ChatGPT ou Google : lequel utiliser?",
    desc="ChatGPT ou Google? Un guide simple pour les aînés : leurs différences, quand chacun aide le plus et pourquoi vérifier les réponses importantes.",
    h1="ChatGPT ou Google : quelle différence?",
    intro="Les deux aident à trouver des réponses, mais ils fonctionnent très différemment. Connaître la différence vous indique lequel utiliser.",
    body="""
<h2>Google vous dirige vers des sources</h2>
<p>Un moteur de recherche comme Google affiche une liste de sites qui correspondent à vos mots. Vous ouvrez les pages et vous les jugez vous-même. C’est un bon choix pour des faits à jour comme les heures d’ouverture, les nouvelles, les prix, les adresses et l’information officielle, parce que vous voyez d’où vient la réponse.</p>
<h2>ChatGPT rédige une réponse pour vous</h2>
<p>ChatGPT est une conversation. Vous posez votre question en mots de tous les jours et il rédige une réponse; vous pouvez poursuivre avec d’autres questions, comme « dis-le plus simplement » ou « donne-moi un exemple ». C’est un bon choix pour expliquer un sujet, rédiger un message ou trouver des idées.</p>
<h2>Les deux peuvent induire en erreur, chacun à sa façon</h2>
<ul>
<li>Avec une recherche, certains résultats sont des publicités ou des pages de faible qualité. Regardez qui a publié la page.</li>
<li>Avec ChatGPT, une réponse peut sembler sûre et être fausse, et il n’indique pas toujours d’où elle vient.</li>
<li>Les moteurs de recherche affichent maintenant souvent un résumé rédigé par l’IA en haut des résultats. Traitez-le de la même façon : utile, mais à vérifier.</li>
</ul>
<h2>Une règle simple</h2>
<ul>
<li><strong>Besoin d’un fait qui peut changer</strong> (heures, prix, nouvelles, règles)? Commencez par une recherche et ouvrez une source officielle.</li>
<li><strong>Besoin de comprendre ou d’écrire quelque chose?</strong> Essayez ChatGPT, puis vérifiez ce qui est important.</li>
<li><strong>Un sujet de santé, d’argent ou de droit?</strong> Servez-vous de l’un ou l’autre pour préparer vos questions, puis consultez une personne qualifiée.</li>
</ul>
<h2>Essayez les deux côte à côte</h2>
<p>La façon la plus simple de sentir la différence est de poser la même question aux deux et de comparer. Pendant une séance, nous le faisons ensemble, avec des questions tirées de votre quotidien.</p>
""",
    cta="Envie d’essayer les deux avec un guide patient? Appelez ou écrivez pour réserver votre première leçon.",
    related=["safe", "expect", "glossary"],
    faq=[("Quelle est la différence entre ChatGPT et Google?", "Google affiche une liste de sites pour que vous jugiez vous-même les sources. ChatGPT rédige une réponse sous forme de conversation et peut expliquer, rédiger et proposer des idées, mais ses réponses peuvent être fausses et doivent être vérifiées."),
         ("Les aînés devraient-ils utiliser ChatGPT ou Google?", "Pour les faits qui changent, comme les heures, les prix et les nouvelles, commencez par une recherche et ouvrez une source officielle. Pour expliquer ou rédiger quelque chose, ChatGPT peut aider, mais vérifiez ce qui est important.")],
  ),
 },
 {
  "id": "groups",
  "en": dict(
    slug="ai-workshops-for-libraries-and-community-groups",
    title="AI Workshops for Libraries, Residences and Community Groups",
    desc="Friendly, hands-on AI workshops for seniors at libraries, residences and community groups in Côte Saint-Luc and Greater Montréal, in English or French.",
    h1="AI workshops for libraries, residences and community groups",
    intro="AI with Robert for Seniors offers friendly, hands-on introductions to AI for groups of older adults in Côte Saint-Luc and Greater Montréal.",
    body="""
<h2>What a workshop covers</h2>
<p>A workshop is built around curiosity rather than technical knowledge. Participants try an AI assistant themselves, with guidance, on tasks such as writing a message, asking a question or exploring an idea. We also cover the limits of AI, why answers should be double-checked, and simple habits for staying safe online.</p>
<h2>Who it suits</h2>
<ul>
<li>Public libraries and cultural centres</li>
<li>Seniors' residences and community associations</li>
<li>Clubs, associations and other community groups</li>
</ul>
<h2>A recent example</h2>
<p>Robert led the workshop "Getting Started with AI: A Friendly Introduction for Seniors" at the Eleanor London Côte Saint-Luc Public Library. The library's Programming and Community Engagement Coordinator, Maria Ressina, shared her feedback in a <a href="__GBP__" rel="noopener">public Google review</a>.</p>
<h2>Language and format</h2>
<p>Workshops can run in English, in French, or in both. Group size, length and the room setup are agreed in advance, so the session suits your space and your members.</p>
<h2>How to arrange one</h2>
<p>Get in touch for a short conversation about your group, the topics of interest and the best date. For individual or small-group lessons, see the main page.</p>
""",
    cta="Planning a program for your members? Call or write to discuss a workshop.",
    related=["safe", "expect", "glossary"],
    faq=[("Do you offer AI workshops for seniors' groups in Montréal?", "Yes. AI with Robert for Seniors offers hands-on introductions to AI for libraries, residences and community groups in Côte Saint-Luc and Greater Montréal, in English, French or both."),
         ("What do participants do in a workshop?", "They try an AI assistant themselves, with guidance, and learn its limits, why to double-check answers and simple habits for staying safe online.")],
  ),
  "fr": dict(
    slug="ateliers-ia-bibliotheques-groupes-communautaires",
    title="Ateliers d’IA pour bibliothèques, résidences et groupes communautaires",
    desc="Ateliers d’IA pratiques pour aînés, offerts aux bibliothèques, résidences et groupes communautaires de Côte-Saint-Luc et Montréal, en français ou en anglais.",
    h1="Ateliers d’IA pour bibliothèques, résidences et groupes communautaires",
    intro="AI with Robert pour aînés propose des initiations conviviales et pratiques à l’IA pour des groupes de personnes aînées à Côte-Saint-Luc et dans le Grand Montréal.",
    body="""
<h2>Le contenu d’un atelier</h2>
<p>Un atelier repose sur la curiosité plutôt que sur des connaissances techniques. Les participants essaient eux-mêmes un assistant d’IA, avec accompagnement, pour des tâches comme rédiger un message, poser une question ou explorer une idée. Nous abordons aussi les limites de l’IA, pourquoi il faut vérifier les réponses et de simples habitudes pour rester en sécurité en ligne.</p>
<h2>À qui il s’adresse</h2>
<ul>
<li>Bibliothèques publiques et centres culturels</li>
<li>Résidences pour aînés et associations communautaires</li>
<li>Clubs, associations et autres groupes communautaires</li>
</ul>
<h2>Un exemple récent</h2>
<p>Robert a animé l’atelier « Getting Started with AI: A Friendly Introduction for Seniors » à la Bibliothèque publique Eleanor London de Côte Saint-Luc. La coordonnatrice de la programmation et de l’engagement communautaire, Maria Ressina, a partagé ses commentaires dans un <a href="__GBP__" rel="noopener">avis Google public</a>.</p>
<h2>Langue et format</h2>
<p>Les ateliers peuvent se donner en français, en anglais ou dans les deux langues. La taille du groupe, la durée et l’aménagement de la salle sont convenus à l’avance, afin que la séance convienne à votre lieu et à vos membres.</p>
<h2>Comment en organiser un</h2>
<p>Communiquez avec nous pour une courte conversation sur votre groupe, les sujets qui l’intéressent et la meilleure date. Pour des leçons individuelles ou en petit groupe, consultez la page principale.</p>
""",
    cta="Vous planifiez une programmation pour vos membres? Appelez ou écrivez pour discuter d’un atelier.",
    related=["safe", "expect", "glossary"],
    faq=[("Offrez-vous des ateliers d’IA pour des groupes d’aînés à Montréal?", "Oui. AI with Robert pour aînés propose des initiations pratiques à l’IA pour des bibliothèques, résidences et groupes communautaires de Côte-Saint-Luc et du Grand Montréal, en français, en anglais ou dans les deux langues."),
         ("Que font les participants pendant un atelier?", "Ils essaient eux-mêmes un assistant d’IA, avec accompagnement, et apprennent ses limites, pourquoi vérifier les réponses et de simples habitudes pour rester en sécurité en ligne.")],
  ),
 },

 {
  "id": "glossary",
  "en": dict(
    slug="ai-words-explained-for-seniors",
    title="AI Words Explained for Seniors: A Plain-Language Glossary",
    desc="What is a prompt? A hallucination? Phishing? A plain-language glossary of 28 AI and online safety words for seniors, with everyday examples.",
    h1="AI words explained in plain language",
    intro="New words can make AI feel harder than it is. Here are 28 of the ones you are most likely to meet, explained simply, with an everyday example where it helps.",
    body="""
<h2>The basics</h2>
<ul>
<li><strong>AI (artificial intelligence).</strong> Computer programs that can do things that usually need a person's judgment, such as writing, answering questions or recognizing speech. It is a tool that follows patterns, not a person.</li>
<li><strong>Chatbot.</strong> A program you type or talk to, and it answers in everyday language. ChatGPT, Gemini and Copilot are chatbots.</li>
<li><strong>ChatGPT.</strong> A popular chatbot. You type a question and it replies in a conversation. It has a free version and paid versions.</li>
<li><strong>Prompt.</strong> What you type or say to the chatbot: your question or request. For example: &ldquo;Explain this bill in simple words.&rdquo;</li>
<li><strong>Generative AI.</strong> AI that creates something new when you ask, such as a letter, a summary or a picture, instead of only looking things up.</li>
<li><strong>Response.</strong> The chatbot's answer to your prompt. You can reply to it, ask it to shorten it or ask it to try again.</li>
<li><strong>Conversation (or chat).</strong> The back-and-forth with a chatbot. Most keep the earlier messages in view, so you can say &ldquo;make that shorter&rdquo; without repeating everything.</li>
</ul>
<h2>Why it can be wrong</h2>
<ul>
<li><strong>Hallucination.</strong> When a chatbot gives an answer that sounds sure but is wrong or made up, such as an opening hour or a name that does not exist. It is the main reason to double-check anything important.</li>
<li><strong>Training data.</strong> The large amount of writing a chatbot learned from before you ever used it. It explains why it can write well and why it can be out of date.</li>
<li><strong>Web search (in a chatbot).</strong> Some chatbots can look things up on the internet before they answer, and can show where the information came from. Open the source when it matters.</li>
<li><strong>Bias.</strong> When an answer leans one way because of the material the AI learned from. A reason to ask for more than one point of view.</li>
<li><strong>Summarize.</strong> Ask the chatbot to shorten a long text into the key points. Handy for a long letter, then read the original for anything that matters.</li>
</ul>
<h2>Staying safe</h2>
<ul>
<li><strong>Personal information.</strong> Details that identify you or give access to your money: passwords, bank and card numbers, your social insurance number. Do not type them into a chat.</li>
<li><strong>Privacy settings.</strong> Choices in an app about what it keeps and shares, including whether your chats may be used to improve the service. Worth a look the first time you use a tool.</li>
<li><strong>Scam.</strong> A trick to get your money or information. Scammers may now use AI to write convincing messages, so a polished message proves nothing.</li>
<li><strong>Phishing.</strong> A message pretending to be your bank, a delivery company or the government to make you click a link or share a code. Contact the organization yourself, using a number you already trust.</li>
<li><strong>Deepfake.</strong> A fake voice, photo or video made with AI that can sound or look real. If a call or video asks for money urgently, hang up and phone the person on their usual number.</li>
<li><strong>Two-step verification.</strong> A second check when you sign in, such as a code sent to your phone. It protects your account even if someone learns your password.</li>
<li><strong>Password manager.</strong> An app that stores your passwords safely so each account can have its own. You remember one strong password instead of many.</li>
</ul>
<h2>Everyday words around AI</h2>
<ul>
<li><strong>Voice assistant.</strong> A feature you speak to, such as Siri or Google Assistant, to set a timer, call someone or ask a quick question.</li>
<li><strong>Account.</strong> Your sign-in for a service, usually with an email address and a password. Some chatbots work without one, with fewer features.</li>
<li><strong>Free plan and paid plan.</strong> Most chatbots offer a free version with limits and a paid one with more features. You can learn a lot on the free plan first.</li>
<li><strong>App.</strong> A program on your phone or tablet. Chatbots come as apps and as websites.</li>
<li><strong>Cloud.</strong> Storage and computing on the internet instead of on your own device. When a chatbot answers, the work happens in the cloud.</li>
<li><strong>Update.</strong> A new version of an app or phone software that adds features and fixes security problems. Installing updates is one of the simplest safety habits.</li>
<li><strong>Screenshot.</strong> A picture of your phone screen. Handy to show a helper exactly what you see, but hide personal details first.</li>
<li><strong>Translate.</strong> Ask a chatbot to put text into another language, such as English to French. Good for understanding, but have a person check anything official.</li>
<li><strong>Dictation.</strong> Speaking instead of typing. Most phones can turn your voice into text, which also works for asking a chatbot a question.</li>
</ul>
<h2>Learning the words with someone beside you</h2>
<p>Many people find these words click faster when they try them on their own device with a patient person next to them. That is what AI with Robert for Seniors offers, at home or online, in English and French.</p>
""",
    cta="Want to try these words in practice? Call or email to book your first lesson.",
    related=["safe", "expect"],
    faq=[("What is a prompt in AI?", "A prompt is what you type or say to a chatbot: your question or request, such as asking it to explain a bill in simple words."),
         ("What is an AI hallucination?", "It is when a chatbot gives an answer that sounds sure but is wrong or made up. That is why anything important should be checked in a second place.")],
  ),
  "fr": dict(
    slug="les-mots-de-lia-expliques-simplement",
    title="Les mots de l’IA expliqués aux aînés : un glossaire en langage simple",
    desc="Qu’est-ce qu’une requête? Une hallucination? L’hameçonnage? Un glossaire en langage simple de 28 mots de l’IA et de la sécurité en ligne, pour aînés.",
    h1="Les mots de l’IA expliqués simplement",
    intro="Les nouveaux mots peuvent rendre l’IA plus compliquée qu’elle ne l’est. Voici 28 des mots que vous rencontrerez le plus souvent, expliqués simplement, avec un exemple du quotidien au besoin.",
    body="""
<h2>Les bases</h2>
<ul>
<li><strong>IA (intelligence artificielle).</strong> Des programmes informatiques capables de faire des choses qui demandent habituellement du jugement humain, comme rédiger, répondre à des questions ou reconnaître la parole. C’est un outil qui suit des modèles, pas une personne.</li>
<li><strong>Agent conversationnel (« chatbot »).</strong> Un programme à qui vous écrivez ou parlez et qui répond dans un langage courant. ChatGPT, Gemini et Copilot en sont des exemples.</li>
<li><strong>ChatGPT.</strong> Un agent conversationnel très connu. Vous posez une question et il répond sous forme de conversation. Il existe une version gratuite et des versions payantes.</li>
<li><strong>Requête (« prompt »).</strong> Ce que vous écrivez ou dites à l’agent conversationnel : votre question ou votre demande. Par exemple : « Explique-moi cette facture en mots simples. »</li>
<li><strong>IA générative.</strong> Une IA qui crée quelque chose de nouveau sur demande, comme une lettre, un résumé ou une image, au lieu de seulement chercher de l’information.</li>
<li><strong>Réponse.</strong> Ce que l’agent conversationnel vous répond. Vous pouvez y répondre, lui demander de raccourcir ou de réessayer.</li>
<li><strong>Conversation.</strong> L’échange avec l’agent conversationnel. La plupart gardent les messages précédents en mémoire, donc vous pouvez dire « raccourcis ça » sans tout répéter.</li>
</ul>
<h2>Pourquoi elle peut se tromper</h2>
<ul>
<li><strong>Hallucination.</strong> Quand l’agent donne une réponse qui semble sûre mais qui est fausse ou inventée, comme une heure d’ouverture ou un nom qui n’existe pas. C’est la principale raison de vérifier tout ce qui est important.</li>
<li><strong>Données d’entraînement.</strong> La grande quantité de textes dont l’agent a appris avant que vous l’utilisiez. Cela explique pourquoi il écrit bien et pourquoi il peut être dépassé.</li>
<li><strong>Recherche sur le Web (dans un agent conversationnel).</strong> Certains agents peuvent chercher sur Internet avant de répondre et indiquer d’où vient l’information. Ouvrez la source quand c’est important.</li>
<li><strong>Biais.</strong> Quand une réponse penche d’un côté à cause des textes dont l’IA a appris. Une bonne raison de demander plus d’un point de vue.</li>
<li><strong>Résumer.</strong> Demander à l’agent de réduire un long texte à l’essentiel. Utile pour une longue lettre, mais lisez l’original pour ce qui compte.</li>
</ul>
<h2>Rester en sécurité</h2>
<ul>
<li><strong>Renseignements personnels.</strong> Les détails qui vous identifient ou donnent accès à votre argent : mots de passe, numéros bancaires et de carte, numéro d’assurance sociale. Ne les tapez pas dans une conversation.</li>
<li><strong>Paramètres de confidentialité.</strong> Les choix d’une application sur ce qu’elle conserve et partage, y compris si vos conversations peuvent servir à améliorer le service. Ils valent un coup d’œil dès la première utilisation.</li>
<li><strong>Arnaque.</strong> Une ruse pour obtenir votre argent ou vos renseignements. Les fraudeurs peuvent maintenant se servir de l’IA pour écrire des messages convaincants : un message bien rédigé ne prouve rien.</li>
<li><strong>Hameçonnage.</strong> Un message qui se fait passer pour votre banque, une entreprise de livraison ou le gouvernement afin de vous faire cliquer sur un lien ou donner un code. Communiquez vous-même avec l’organisme, à un numéro que vous connaissez déjà.</li>
<li><strong>Hypertrucage (« deepfake »).</strong> Une fausse voix, photo ou vidéo créée avec l’IA qui peut sembler vraie. Si un appel ou une vidéo réclame de l’argent d’urgence, raccrochez et rappelez la personne à son numéro habituel.</li>
<li><strong>Vérification en deux étapes.</strong> Une deuxième vérification à la connexion, comme un code envoyé à votre téléphone. Elle protège votre compte même si quelqu’un découvre votre mot de passe.</li>
<li><strong>Gestionnaire de mots de passe.</strong> Une application qui range vos mots de passe en lieu sûr pour que chaque compte ait le sien. Vous retenez un seul mot de passe solide au lieu de plusieurs.</li>
</ul>
<h2>Les mots du quotidien autour de l’IA</h2>
<ul>
<li><strong>Assistant vocal.</strong> Une fonction à qui vous parlez, comme Siri ou l’Assistant Google, pour régler une minuterie, appeler quelqu’un ou poser une question rapide.</li>
<li><strong>Compte.</strong> Votre identifiant pour un service, habituellement une adresse courriel et un mot de passe. Certains agents fonctionnent sans compte, avec moins de fonctions.</li>
<li><strong>Version gratuite et forfait payant.</strong> La plupart des agents offrent une version gratuite avec des limites et une version payante avec plus de fonctions. On peut beaucoup apprendre avec la version gratuite d’abord.</li>
<li><strong>Application.</strong> Un programme sur votre téléphone ou votre tablette. Les agents conversationnels existent en applications et en sites Web.</li>
<li><strong>Nuage (infonuagique).</strong> Le stockage et le calcul faits sur Internet plutôt que sur votre appareil. Quand un agent répond, le travail se fait dans le nuage.</li>
<li><strong>Mise à jour.</strong> Une nouvelle version d’une application ou du logiciel de votre téléphone, qui ajoute des fonctions et corrige des failles de sécurité. Installer les mises à jour est l’une des habitudes de sécurité les plus simples.</li>
<li><strong>Capture d’écran.</strong> Une image de l’écran de votre téléphone. Pratique pour montrer à un aidant exactement ce que vous voyez, mais cachez d’abord les renseignements personnels.</li>
<li><strong>Traduire.</strong> Demander à l’agent de mettre un texte dans une autre langue, par exemple de l’anglais au français. Utile pour comprendre, mais faites vérifier par une personne tout ce qui est officiel.</li>
<li><strong>Dictée.</strong> Parler au lieu de taper. La plupart des téléphones transforment votre voix en texte, ce qui sert aussi à poser une question à un agent conversationnel.</li>
</ul>
<h2>Apprivoiser les mots avec quelqu’un à vos côtés</h2>
<p>Beaucoup de gens trouvent que ces mots deviennent clairs plus vite quand ils les essaient sur leur propre appareil, avec une personne patiente à côté. C’est ce que propose AI with Robert pour aînés, à domicile ou en ligne, en français et en anglais.</p>
""",
    cta="Envie d’essayer ces mots en pratique? Appelez ou écrivez pour réserver votre première leçon.",
    related=["safe", "expect"],
    faq=[("Qu’est-ce qu’une requête (prompt) en IA?", "C’est ce que vous écrivez ou dites à un agent conversationnel : votre question ou votre demande, par exemple lui demander d’expliquer une facture en mots simples."),
         ("Qu’est-ce qu’une hallucination de l’IA?", "C’est quand un agent conversationnel donne une réponse qui semble sûre mais qui est fausse ou inventée. C’est pourquoi tout ce qui est important doit être vérifié ailleurs.")],
  ),
 },
]
