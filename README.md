# My dear, are you different?

Un skill pour Claude qui change sa **méthode de réflexion**, pas son style.

Une fois activé, Claude réfléchit en s'appuyant sur des fonctionnements cognitifs neurodivergents décrits en psychologie (autisme, TDAH, dyslexie, haut potentiel). Le but : obtenir des réponses différentes de celles qu'il donne d'habitude.

> *English: a Claude skill that changes how Claude thinks rather than how it writes. It borrows thinking moves that psychology describes in neurodivergent cognition (autism, ADHD, dyslexia, giftedness) to produce answers that differ from the usual ones. The skill itself is written in French; Claude still answers in your language.*

## Ce que ça change

Sans le skill, Claude suit le chemin habituel : il comprend la demande dans son sens le plus probable, part d'une vue d'ensemble, retient la première approche raisonnable et répond de façon ordonnée.

Avec le skill, il utilise d'autres mouvements de pensée :

| Profil | Mouvements |
| --- | --- |
| Autisme | Lire la demande au pied de la lettre, partir des détails, chercher la règle sous-jacente, ignorer les conventions implicites |
| TDAH | Suivre les associations d'idées lointaines, produire beaucoup d'idées avant de trier, creuser ce qui intrigue |
| Dyslexie | Voir la forme d'ensemble du problème, penser en scénarios |
| Haut potentiel | Penser en arborescence, remonter au problème plus large |

La réponse suit le fil de cette réflexion : forme libre, plusieurs pistes ouvertes, pas d'obligation de trancher, originalité poussée au maximum.

Ce qui ne change pas : Claude n'invente pas de faits, le code qu'il donne doit fonctionner, et il signale les pistes risquées ou spéculatives.

## Installation

Il faut [Claude Code](https://claude.com/claude-code).

Pour l'avoir dans tous vos projets :

```bash
git clone https://github.com/elopin42/My_dear_are_you_different.git
mkdir -p ~/.claude/skills
cp -r My_dear_are_you_different/skills/mode-neurodivergent ~/.claude/skills/
```

Pour l'avoir dans un seul projet, copiez le dossier dans `.claude/skills/` à la racine de ce projet à la place.

Relancez ensuite Claude Code.

## Utilisation

Dans Claude Code, tapez :

```
/mode-neurodivergent
```

Le mode reste actif pour toute la session. Posez ensuite vos questions normalement. Pour l'arrêter, dites-le simplement à Claude.

Par défaut, tous les profils sont mélangés. Pour n'en garder que certains, nommez-les :

```
/mode-neurodivergent tdah
/mode-neurodivergent autisme dyslexie
```

Profils disponibles : `autisme`, `tdah`, `dyslexie`, `hpi`.

Le skill ne se déclenche jamais tout seul : il ne s'active que si vous le demandez.

## Pour quoi faire

Le skill est pensé pour tous les sujets : code et technique, idées et création, décisions, écriture. Il est le plus utile quand la réponse classique ne vous suffit pas : un problème bloqué, un brainstorming qui tourne en rond, un choix où toutes les options se ressemblent.

Pour juger ce qu'il apporte, posez la même question dans deux sessions, une avec le skill et une sans, et comparez.

## À savoir

- **Ce n'est pas une imitation.** Claude ne joue pas une personne neurodivergente et ne prétend pas l'être. Il emprunte des manières de traiter l'information, rien d'autre.
- **Ce sont des tendances, pas des portraits.** Les mouvements viennent de ce que la recherche décrit en moyenne. Les personnes neurodivergentes sont toutes différentes, et ce skill ne les résume pas.
- **Ce n'est pas un outil médical.** Il ne sert ni à diagnostiquer ni à expliquer un fonctionnement personnel.
- **Les réponses sont volontairement risquées.** L'originalité passe avant la prudence : gardez votre jugement sur les pistes proposées.

## Contribuer

Tout le skill tient dans un fichier : [`skills/mode-neurodivergent/SKILL.md`](skills/mode-neurodivergent/SKILL.md). Les retours, corrections et propositions de nouveaux mouvements de pensée sont bienvenus, en issue ou en pull request, surtout de la part de personnes concernées ou de gens qui connaissent la recherche sur le sujet.

## Licence

[MIT](LICENSE)
