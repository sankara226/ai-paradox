// Survey content, French and English. The page and the analysis both use these ids.
window.SURVEY = {
  ui: {
    fr: {
      title: "Ce qu'on pense vraiment de l'IA",
      intro: "Un questionnaire anonyme de 5 minutes pour un projet de recherche sur notre rapport à l'intelligence artificielle. Aucune donnée personnelle (nom, email) n'est collectée. Les réponses anonymes sont publiées dans un jeu de données public.",
      consent: "J'ai 15 ans ou plus et j'accepte que mes réponses anonymes soient utilisées et publiées.",
      start: "Commencer",
      next: "Suivant",
      submit: "Envoyer",
      required: "Réponds à toutes les questions pour continuer.",
      labelHuman: "Créé par une personne",
      labelAI: "Créé avec l'IA",
      blockA: "Toi et l'IA",
      blockB: "Note ces contenus",
      blockBIntro: "Pour chaque contenu, l'auteur est indiqué au-dessus. Donne ton avis honnête.",
      blockC: "Humain ou IA ?",
      blockCIntro: "Pour chaque texte, devine s'il a été écrit par une personne ou par une IA.",
      blockD: "Pour finir",
      thanks: "Merci !",
      debrief: "Une précision : dans la partie « Note ces contenus », les étiquettes « personne » ou « IA » étaient attribuées au hasard. Tout le monde a vu exactement les mêmes contenus. Le but était de mesurer si l'étiquette seule change notre jugement. Les résultats sont publiés et mis à jour sur le dépôt du projet.",
      seeResults: "Voir les résultats",
      already: "Tu as déjà répondu depuis ce navigateur. Merci !",
      error: "L'envoi a échoué. Vérifie ta connexion et réessaie."
    },
    en: {
      title: "What we really think about AI",
      intro: "An anonymous 5-minute survey for a research project on how we feel about artificial intelligence. No personal data (name, email) is collected. Anonymous answers are published in a public dataset.",
      consent: "I am 15 or older and I agree that my anonymous answers can be used and published.",
      start: "Start",
      next: "Next",
      submit: "Submit",
      required: "Answer every question to continue.",
      labelHuman: "Made by a person",
      labelAI: "Made with AI",
      blockA: "You and AI",
      blockB: "Rate these pieces",
      blockBIntro: "Each piece shows who made it above it. Give your honest opinion.",
      blockC: "Human or AI?",
      blockCIntro: "For each text, guess whether a person or an AI wrote it.",
      blockD: "Last questions",
      thanks: "Thank you!",
      debrief: "One thing to know: in the \"Rate these pieces\" part, the labels \"person\" or \"AI\" were assigned at random. Everyone saw exactly the same pieces. The goal was to measure whether the label alone changes our judgment. Results are published and updated in the project repository.",
      seeResults: "See the results",
      already: "You already answered from this browser. Thank you!",
      error: "Sending failed. Check your connection and try again."
    }
  },

  // Block A: attitudes. type "choice" = one option, "scale" = 1 to 5 agreement.
  blockA: [
    { id: "a1_use", type: "choice",
      fr: { q: "À quelle fréquence utilises-tu des outils d'IA (ChatGPT, Gemini, Midjourney...) ?", o: ["Jamais", "Quelques fois par mois", "Chaque semaine", "Chaque jour"] },
      en: { q: "How often do you use AI tools (ChatGPT, Gemini, Midjourney...)?", o: ["Never", "A few times a month", "Every week", "Every day"] } },
    { id: "a2_recommend", type: "choice",
      fr: { q: "As-tu déjà conseillé un outil d'IA à quelqu'un ou partagé un contenu qui en fait la promotion ?", o: ["Oui", "Non"] },
      en: { q: "Have you ever recommended an AI tool to someone or shared content promoting AI?", o: ["Yes", "No"] } },
    { id: "a3_feeling", type: "choice",
      fr: { q: "Face à la place de l'IA dans ta vie quotidienne, tu te sens plutôt :", o: ["Enthousiaste", "Inquiet ou inquiète", "Les deux autant", "Ni l'un ni l'autre"] },
      en: { q: "About AI's place in your daily life, you feel mostly:", o: ["Excited", "Worried", "Both equally", "Neither"] } },
    { id: "a4_like_less", type: "scale",
      fr: { q: "Quand j'apprends qu'un post a été fait avec l'IA, je l'apprécie moins." },
      en: { q: "When I find out a post was made with AI, I like it less." } },
    { id: "a5_tired", type: "scale",
      fr: { q: "J'en ai marre des contenus générés par IA dans mes fils d'actualité." },
      en: { q: "I'm tired of AI-generated content in my feeds." } },
    { id: "a6_ok_me", type: "scale",
      fr: { q: "C'est normal que j'utilise l'IA pour mes cours, mon travail ou mes posts." },
      en: { q: "It's fine for me to use AI for my studies, work or posts." } },
    { id: "a7_ok_others", type: "scale",
      fr: { q: "C'est normal que les autres utilisent l'IA pour leurs posts sans le dire." },
      en: { q: "It's fine for other people to use AI for their posts without saying so." } },
    { id: "a8_suspected", type: "choice",
      fr: { q: "As-tu déjà pensé ou dit « c'est fait par IA » à propos du contenu de quelqu'un ?", o: ["Oui", "Non"] },
      en: { q: "Have you ever thought or said \"this is AI\" about someone's content?", o: ["Yes", "No"] } },
    { id: "a9_confident", type: "scale",
      fr: { q: "Je suis capable de reconnaître un contenu fait par IA." },
      en: { q: "I can tell when content was made by AI." } }
  ],
  scale: {
    fr: ["Pas du tout d'accord", "Plutôt pas d'accord", "Neutre", "Plutôt d'accord", "Tout à fait d'accord"],
    en: ["Strongly disagree", "Disagree", "Neutral", "Agree", "Strongly agree"]
  },

  // Block B: same pieces for everyone, random label per piece (2 human, 2 AI).
  blockBQuestions: {
    fr: { quality: "Qualité (1 = très mauvais, 7 = excellent)", effort: "Effort qu'il a demandé (1 = aucun, 7 = énorme)", share: "Tu le partagerais ?", shareO: ["Oui", "Non"] },
    en: { quality: "Quality (1 = very poor, 7 = excellent)", effort: "Effort it took (1 = none, 7 = huge)", share: "Would you share it?", shareO: ["Yes", "No"] }
  },
  blockB: [
    { id: "b1", kind: "image", src: "stimuli/b1.jpg",
      fr: { caption: "Illustration pour un festival de musique de quartier" },
      en: { caption: "Illustration for a neighborhood music festival" } },
    { id: "b2", kind: "text",
      fr: { caption: "Légende Instagram d'un café", body: "Lundi, 7h42. Le premier croissant sort du four, la machine siffle, Karim met la playlist trop fort comme d'habitude. Si tu passes avant 9h, le café filtre est à 2 €. On t'attend." },
      en: { caption: "Instagram caption for a café", body: "Monday, 7:42. The first croissant comes out of the oven, the machine hisses, Karim plays the playlist too loud as usual. Come by before 9 and filter coffee is €2. See you there." } },
    { id: "b3", kind: "text",
      fr: { caption: "Très court texte", body: "Ma grand-mère gardait les boutons de chaque vêtement qu'elle jetait. Une boîte en fer pleine, des centaines. Quand elle est morte, on a voulu la vider. Personne n'a pu. Elle est sur mon étagère. Je ne sais pas à quoi elle sert. Je sais seulement que je ne la jetterai pas." },
      en: { caption: "Very short story", body: "My grandmother kept the buttons from every piece of clothing she threw away. A tin box full of them, hundreds. When she died we tried to empty it. Nobody could. It's on my shelf now. I don't know what it's for. I only know I won't throw it away." } },
    { id: "b4", kind: "text",
      fr: { caption: "Script d'une pub de 15 secondes pour des baskets", body: "Plan 1 : des baskets neuves, blanches, posées sur un trottoir mouillé. Plan 2 : quelqu'un court sous la pluie, on n'entend que les pas. Plan 3 : les mêmes baskets, couvertes de boue, posées devant une porte. Texte à l'écran : « Faites pour être salies. » Logo." },
      en: { caption: "Script for a 15-second sneaker ad", body: "Shot 1: new white sneakers on a wet sidewalk. Shot 2: someone runs in the rain, we only hear the steps. Shot 3: the same sneakers, covered in mud, left by a front door. On-screen text: \"Made to get dirty.\" Logo." } }
  ],

  // Block C: guess the origin. "truth" is known by the analysis only, never shown.
  blockCQuestions: {
    fr: { guess: "Qui l'a écrit ?", o: ["Une personne", "Une IA"], conf: "Sûr de toi ? (1 = pas du tout, 5 = totalement)" },
    en: { guess: "Who wrote it?", o: ["A person", "An AI"], conf: "How sure are you? (1 = not at all, 5 = completely)" }
  },
  blockC: [
    { id: "c1", truth: "human",
      fr: { body: "Salut l'équipe de la Maison Kayser, la dernière fois que je suis venu au sein de votre café comme à mon habitude j'ai décidé de changer ma commande habituelle et prendre un latté zéro calories et un menu avec les pancakes fluffly et le BLT sandwhich cependant j'ai été un peu déçu à cause de la qualité du sandwich j'ai eu de nombreux mots de vendre donc je ne sais pas si c'est une erreur occasionelle mais histoire d'éviter que cela arrive à qui que se soit je laisse ce commentaire." },
      en: { body: "Hi Maison Kayser team, last time I came to your cafe like I usually do i decided to change my usual order and get a zero calorie latte and a menu with the fluffly pancakes and the BLT sandwhich but i was a bit disappointed because of the quality of the sandwich i had a lot of stomach ache so i dont know if its an occasional mistake but just to avoid this happening to anyone i leave this comment." } },
    { id: "c2", truth: "ai",
      fr: { body: "Ce restaurant est une vraie pépite ! L'ambiance est chaleureuse, le service impeccable et chaque plat est un voyage pour les papilles. Je recommande vivement, une adresse à ne pas manquer !" },
      en: { body: "This restaurant is a true gem! The atmosphere is warm, the service impeccable, and every dish is a journey for the taste buds. Highly recommend, a must-visit spot!" } },
    { id: "c3", truth: "human",
      fr: { body: "Hey les gars, avant de dire quoi que ce soit je voulais juste tous vous remercier, ça a été un long chemin de création de contenu avec des jours sombres mais me voilà aujourd'hui avec 1M d'abonnés et je vis de ma passion de partager du contenu fitness et c'est grâce à vous, JE VOUS AIME TROP LES GARS." },
      en: { body: "Hey guys, before saying anything just want to thank all of you, it's been a long journey of creating content with some dark days but here i am today with 1M followers and living from my passion of sharing fitness content and this is because of you, I LOVE YOU SO MUCH GUYS." } },
    { id: "c4", truth: "ai",
      fr: { body: "Le vrai succès ne se mesure pas à ce que l'on possède, mais à ce que l'on construit chaque jour. Restez concentré, restez humble, et n'oubliez jamais pourquoi vous avez commencé." },
      en: { body: "True success isn't measured by what you own, but by what you build every day. Stay focused, stay humble, and never forget why you started." } }
  ],

  blockD: [
    { id: "d1_age", type: "choice",
      fr: { q: "Ton âge", o: ["15-17", "18-24", "25-34", "35-49", "50+"] },
      en: { q: "Your age", o: ["15-17", "18-24", "25-34", "35-49", "50+"] } },
    { id: "d2_status", type: "choice",
      fr: { q: "Tu es", o: ["Lycéen ou étudiant", "En emploi", "Indépendant ou freelance", "Sans emploi", "Autre"] },
      en: { q: "You are", o: ["Student", "Employed", "Self-employed / freelance", "Unemployed", "Other"] } },
    { id: "d3_country", type: "choice",
      fr: { q: "Tu vis en", o: ["France", "Autre pays d'Europe", "Afrique", "Amérique du Nord", "Autre"] },
      en: { q: "You live in", o: ["France", "Other European country", "Africa", "North America", "Other"] } }
  ]
};
