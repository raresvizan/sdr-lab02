# Lab 06: Recombee - interacțiuni și recomandări

Scriptul [`lab06/recombee_interactions.py`](lab06/recombee_interactions.py) generează utilizatori și interacțiuni de tip `AddDetailView`, le trimite în Recombee în loturi (`Batch`) și rulează `RecommendItemsToUser`.

## Interacțiuni trimise
- Utilizatori generați: `user_001` .. `user_020` + `demo_user` (utilizator demonstrativ)
- Interacțiuni `AddDetailView`: 153 în total (peste minimul de 100 cerut)
- Trimise în loturi de câte 100 prin `Batch`, cu `cascade_create=True` (utilizatorii sunt creați automat)
- `demo_user` are câteva vizualizări inițiale pe primele item-uri din catalog
- Verificate în Recombee Admin UI (secțiunile **Users** și **Interactions**)

## Exemplu de recomandări (`RecommendItemsToUser` pentru `demo_user`)
Apel cu `return_properties=True`:

```
  1. itemId=14560 | title=Paul Blart: Mall Cop | genres=Action Adventure Comedy Family
  2. itemId=274854 | title=The Last Witch Hunter | genres=Fantasy Action Adventure
  3. itemId=39563 | title=The Eclipse | genres=Drama Horror Romance
  4. itemId=14165 | title=Ta Ra Rum Pum | genres=Family Comedy Romance
  5. itemId=2008 | title=The Promise | genres=Fantasy Drama Action Thriller Romance
```

# Lab 05: Cosine Similarity

#### CEA MAI ASEMANATOARE PERECHE DE FILME
  'The Walk'  <->  'Man on Wire'
  Scor cosine similarity: 0.5771

  Are sens:
  
  -> The Walk: The story of French high-wire artist Philippe Petit's attempt to cross the Twin Towers of the World Trade Center in 1974.
  
  -> Man on Wire: On August 7th 1974, French tightrope walker Philippe Petit stepped out on a high wire, illegally rigged between New York's World Trade Center twin towers, then the world's tallest buildings. After nearly an hour of performing on the wire, 1,350 feet above the sidewalks of Manhattan, he was arrested. This fun and spellbinding documentary chronicles Philippe Petit's "highest" achievement.

#### TOP 3 FILME SIMILARE (exemplu, primele 15 filme)
  Avatar:
     Apollo 18 (0.19), The American (0.17), The Matrix (0.13)

  Pirates of the Caribbean: At World's End:
     What's Love Got to Do with It (0.17), My Blueberry Nights (0.15), The Descendants (0.12)

  Spectre:
     Never Say Never Again (0.26), From Russia with Love (0.20), Thunderball (0.19)
  
  The Dark Knight Rises:
     The Dark Knight (0.30), Batman Forever (0.30), Batman Returns (0.29)
  
  John Carter:
     Get Carter (0.20), The Marine 4: Moving Target (0.16), Raising Cain (0.12)
  
  Spider-Man 3:
     Spider-Man (0.28), Spider-Man 2 (0.25), Arachnophobia (0.24)
  
  Tangled:
     Out of Inferno (0.15), TRON: Legacy (0.14), The Lord of the Rings: The Two Towers (0.10)
  
  Avengers: Age of Ultron:
     The Avengers (0.15), Iron Man 2 (0.13), Iron Man (0.13)
  
  Harry Potter and the Half-Blood Prince:
     Harry Potter and the Goblet of Fire (0.34), Harry Potter and the Order of the Phoenix (0.30), Harry Potter and the Prisoner of Azkaban (0.18)
  
  Batman v Superman: Dawn of Justice:
     Batman Returns (0.14), The Dark Knight Rises (0.13), Defendor (0.13)
  
  Superman Returns:
     Superman IV: The Quest for Peace (0.32), Superman II (0.30), Superman (0.22)
  
  Quantum of Solace:
     Never Say Never Again (0.21), Spectre (0.17), Diamonds Are Forever (0.16)
  
  Pirates of the Caribbean: Dead Man's Chest:
     Pirates of the Caribbean: The Curse of the Black Pearl (0.15), Pirates of the Caribbean: On Stranger Tides (0.15), Firewall (0.13)
  
  The Lone Ranger:
     The Legend of the Lone Ranger (0.21), Meet the Deedles (0.18), Torque (0.15)
  
  Man of Steel:
     The Chronicles of Riddick (0.19), Sunshine (0.17), Prometheus (0.16)

# Lab 04: Dezvoltarea unei ontologii în WebProtege cu succes: [Ontologie](https://webprotege.stanford.edu/#projects/eee54ace-e8f0-406c-bd16-160c046085b3)

# Lab 03 - Recombee: înregistrare itemi cu succes

# Lab 02 – Recombee: înregistrare proprietăți

## Dataset
- Domeniu: filme
- Sursă: [The Movies Dataset](https://www.kaggle.com/datasets/abdallahwagih/movies)
- Număr de intrări: 4000+
- Fișier: `movies.csv`

## Proprietăți înregistrate în Recombee
| Proprietate | Tip | Descriere |
|---|---|---|
| title | string | Titlul filmului |
| genres | string | Genurile filmului |
| vote_average | double | Nota medie |
| runtime | double | Durata în minute |
| homepage | string | Site-ul oficial |
| keywords | string | Cuvinte cheie |
| original_language | string | Limba originală |
| overview | string | Rezumat |
| popularity | double | Scor de popularitate |
| cast | string | Distribuția |
| director | string | Regizorul |
