---
title: "emollick/eco-library README: Umberto Eco's library, a 3D map"
type: source
source_type: repo
url: https://github.com/emollick/eco-library
published: 2026-12-25
fetched: 2026-12-27
---

# Umberto Eco's library: a 3D map

**Open the map: https://umberto-eco-library-3d.netlify.app**

![The long corridor of the flat, as the map draws it](eco-map/preview.jpg)

A walk-through 3D model of Umberto Eco's private library as it stood in his flat on Piazza
Castello in Milan: six rooms, 57 bookcases and some 27,500 books. Two library catalogues, the
photographs of the shelves and the films made in the flat give a name to 5,461 of them, and
nearly all of these have a few lines on what they are about. The rest stand in their places
without a title.

The library held about 33,000 books. The rare books, about 1,300 volumes with the 36
incunabula, have been at the Biblioteca Nazionale Braidense in Milan since 2021, where a
room keeps them in Eco's own order. The working library, donated by the family to the
State and lent to the University of Bologna, stayed in the flat until the spring of 2026
and opened on 1 July 2026 as the Biblioteca Eco in Palazzo Poggi, its rooms laid out by
subject as Eco kept them, with over 32,000 volumes.

## What the page does

The map opens with three ways in. *Take a tour* lists fourteen guided tours: the books behind
the novels and the essays, the strangest of the rare books, books that lie, imaginary lands, the
comics, the popular fiction. Each walks the visitor from book to book and says what Eco did with
it. There are 261 stops, and at 97 of them the card quotes Eco or his family word for word and
says where. *Walk in* puts the visitor in the rooms at eye level. *See the whole flat* shows the
six rooms from above.

In the rooms the arrow keys walk and turn, a click on the floor goes there, and a click on a
book, a bookcase or a thing goes up to it and opens its card. The card of a book says what it is
about and which sources that rests on, how certain its place is and why, and what the librarians
found in Eco's own copy: the dedication with the giver's name, the notes in the margins, the
underlining, the folded corners, the papers left between the pages. It links to the catalogue's
record, or to the second of the film in which the spine can be read. The furniture, the works of
art and the curiosities have cards too.

The books are as high, as thick and as coloured as the photographs show them at their place, and
stand, lean or lie as they do there. A title on a spine is a real one, set in type chosen for the
map. The spines can also be coloured by language, subject, century, certainty or source, by the
marks Eco left in his books, by whether a copy was given to him, and by whether the films show the
bookcase. The rooms can be seen by daylight and by lamplight.

The search finds a book by its title, author, subject, description, giver or marks, and finds the
tours, the bookcases and the things as well. Under *More* are a book at random, the 153 books that
Eco read, collected or quoted for his novels and essays, his own copies sorted by what they carry,
and the walk he took through the rooms for a film in 2015, replayed along the same way. The address
says where the visitor is, so the browser's back button works and a copied link opens on the same
view. The page works on a telephone too.

**English titles.** A book's own title, in the language it was printed in, is the default and is
never replaced. With *English titles* switched on, an English title is shown wherever a title
appears, and the own title stays on the card. Where a published English edition or a standard
English title exists, that is what the page shows. Otherwise it is a literal translation made for
this map, and the card says so, so that nobody goes looking for an edition that does not exist.

## What is in the map

| | |
|---|---|
| books | 27,471 on the shelves and in the piles of 6 rooms and 57 bookcases. Another 16 fit no bookcase and lie on a table of their own, and 104 Braidense records of the ECO.04 section are listed as reference entries on a table in the study |
| books with a name | 5,461, the reference entries not counted: 428 read in the films, 170 in photographs, 4,863 from the two catalogues |
| how they got their place | 1,814 by the Braidense's shelfmark, 2,554 by the inventory number that the University of Bologna gave them shelf by shelf, 548 seen there in a film or a photograph, 529 by their subject or their room, 16 on no shelf |
| how certain the place is | certain for 1,998, likely for 2,533, a guess for 930 |
| catalogue records | 2,105 from the Braidense, of which 1,816 (sections ECO.01 to ECO.03) are drawn as spines, 185 are records of sets drawn through their volumes, and 104 belong to ECO.04, the section the library created to gather Eco's own publications for research; 3,047 from Bologna |
| what a book is about | 4,959 books and reference entries (4,379 works) have a text written for the map from named sources, 282 more a line on the edition, and 214 a sentence on their author |
| notes on Eco's copies (Bologna) | 1,014 dedicated to him and 6 he inscribed himself, 860 with the words transcribed; 1,698 with notes in the margins, 1,659 underlined, 1,403 with folded corners, 695 with papers left inside, 2,607 stamped with his bookplate |
| things in the rooms | 144, among them 48 works of art and the piano, whose twelve piles hold 147 books, each where the film shows it |
| on film | 26 of the 57 bookcases; the others are known from photographs alone |
| guided tours | 14 with 261 stops; 97 stops quote Eco or his family from a named, linked source, and 47 show a picture of the book from Wikimedia Commons |
| English titles | 4,603: 889 of published English editions or standard titles of classical works, 3,714 literal translations made for the map |

A record is a catalogue entry, never a count of volumes: the record of a set stands behind its
volumes, works bound together share a shelfmark, and the ECO.04 entries are references. Every
book says how it is known and how certain its place is.

## Sources

- **Biblioteca Nazionale Braidense**, fondo Umberto Eco: 2,105 records with shelfmarks ECO.01 to
  ECO.04, exported in UNIMARC and flattened to CSV (`eco-sources/braidense_eco_all.*`). The
  catalogue documents the transferred collection and its order. Its ECO.04 section brings together
  publications by Eco for research and does not by itself establish that a copy was in the flat.
- **University of Bologna**, catalogue SBN-UBO: the 3,047 records with the possessor "Eco,
  Umberto", with the notes on Eco's copies (inventory number, dedications, underlinings,
  ex-libris), harvested with `eco-sources/scripts/bologna_harvest.py` into
  `eco-sources/bologna_eco_modern.jsonl`.
- **Fondazione Umberto Eco**, "Le biblioteche": the photographs of every bookcase, lettered from A
  to S, with the subject of each. They give the bookcases their subjects, and the books on 26 of
  them their height, colour and posture.
- **Films.** The 2022 documentary *Umberto Eco: La biblioteca del mondo* and its trailers, the
  2015 conversation *Umberto Eco, Sulla memoria* with its walk through the rooms, news films of the
  Braidense and of the shelves in Bologna, and two interviews by the Louisiana Channel: twelve
  videos, listed in `eco-video/videos.json`. The spines were read frame by frame
  (`eco-video/spines_*.jsonl`, `eco-video/dense/`). What stands on each, book by book, and when and
  where it was seen, is in `eco-map/stage/readings_books.py` and `eco-map/stage/piano_books.py`.
- **Photographs.** The Fondazione's survey, the photographs of the rooms published by
  CriticaLetteraria, Andrea Zanni's of 2010, and press photographs of the flat and of the shelves
  in Bologna. `eco-sources/eco-photos/sources.json` lists each with its address, its credit and
  what can be read in it.
- **What the books are about.** Catalogue records, the publishers' own pages, old and new
  reference works, Wikipedia, and what Eco wrote about a book in his own. Each text names its
  sources (`eco-map/stage/about_books.txt`).
- **Eco's own words** about the library, from his essays, interviews, *This Is Not the End of the
  Book* and the films, collected with citations in `eco-sources/experience/quotes.json`, and
  Nuovo and Coletto's article of 2022 on the 36 incunabula (`eco-sources/aib_224.pdf`).

## How the map is made

**The rooms.** No plan of the flat has been published. The rooms and bookcases follow the
Fondazione's photographs, the films and the accounts of visitors (`eco-video/layout.json`;
`eco-video/layout.md` says what each measure rests on). The living room and the entrance hall are
drawn to the measures that several views in the films and photographs give when they are fitted
together (`eco-map/look/NOTES_ROOMS.md`).

**Which shelf a book stands on.** Where a film or a photograph shows a spine on its shelf, the book
stands there. A rare book follows its shelfmark at the Braidense, which keeps the order of Eco's
cabinets. Some 2,600 books of the working library carry an inventory number that the University of
Bologna gave out shelf by shelf, so the number tells the bookcase, mostly the bay, and sometimes
the very shelf (`eco-map/reread/NOTES_NUMBERS.md` says what this rests on and how it was tested).
The remaining books go to the bookcase whose subject fits them, by the rules in
`eco-map/subject_map_eco.json`, and count as guesses. Every slot that no named book fills holds a
nameless one, so that the shelves are full.

**How a shelf looks.** The Fondazione's photographs were read shelf by shelf for the boards, the
standing and leaning books and the lying piles, and for the height and the colour of each book
(`eco-map/look/`). The light in the rooms is computed beforehand, once for the day and once for the
evening, by a small program written for the map (`eco-map/bake/`).

**What the cards say.** A generator joins the catalogues, the readings, the mapping tables and the
tours into one list (`eco-map/README_data.md`), and a last step adds the furnishing of the rooms and
the texts of the cards (`eco-map/README.md`). The tours are written in `eco-map/tours_eco.json`.
Each caption is an exhibition label, and each quotation is word for word from a named, linked
source: the *Paris Review* interview, *This Is Not the End of the Book*, the Tanner and Borges
lectures, essays and columns, the Louisiana Channel interviews, the family's words in the
documentary and at the Braidense.

## Layout of this repository

| folder | contents |
|---|---|
| `eco-map/` | the page and its build (`README.md`), the generator of the list of books with its tables, texts and catalogue extracts (`README_data.md`), and the description of the data (`schema_eco.md`) |
| `eco-video/` | the layout of the rooms and bookcases, the spine readings of each film, the list of books they give, the inventory of the things the films show, the piles on the piano, the list of films, and the scripts that cut the frames and join the readings |
| `eco-sources/` | the exports of the two catalogues and the scripts that harvested them, the lists of sources and photographs, the article on the incunabula, and `experience/` (quotations, things, notable books, incunabula, the arrangement of the rooms) |
| `netlify/` | how the site is put online |

## What is not here

The films and the frames cut from them, the photographs of the rooms (other than Zanni's, which he
released under CC BY-SA), and the pictures on the live site that are cut from either are not in
the repository, because the rights in them belong to other people. A page built from this
repository is therefore the page of the live site less those pictures: the cards of the things
have no picture, most of the frames on the walls hold plain paper, as they do in the preview and
on the covers of four tours, and some 300 books that wear their own spine or cover on the live
site wear a drawn one. Everything else is the same. `NOTICE.md` says which pictures these are and
whose.

The subtitles of the films, the cache of Wikipedia lookups, and the full texts of the two
copyrighted works the research read (Eco and Carrière's book and the *Paris Review* interview) are
left out as well. `.gitignore` keeps all of these out of a working copy's commits.

## Building the map

```sh
cd eco-map
python3 build_eco.py                       # dist/site/, a folder for any web host, and dist/eco-map.html, the whole map in one file
python3 -m http.server 8000 -d dist/site   # then open http://localhost:8000
```

That needs nothing but Python 3. After a change in the texts of the cards, the furnishing or the
arrangement of the shelves, `bash data.sh` (Python with NumPy and OpenCV, and Node) comes before
`build_eco.py` and takes about a quarter of a minute. After a change in the catalogues, the readings
of the spines, the mapping tables or the tours, `python3 gen_books_eco.py` comes before both.
`eco-map/README.md` and `eco-map/README_data.md` describe the steps, the light, the pictures and the
checks.

The descriptions from Wikipedia have a pipeline of their own (`fetch_descriptions_eco.py` and the
scripts around it, in `eco-map/README_data.md`). Wikipedia allows about 500 requests an hour from
one address, so a full run takes many hours. Its results are committed, and the map builds without
it. The two `convert_*.py` scripts read the catalogue exports from the path in their `SRC` constant;
point it at `../eco-sources/` when running from a checkout. To read the spines from scratch,
`eco-video/README.md` has the commands that fetch the films, cut the frames and drop the duplicates,
and `eco-video/build_books_by_wall_eco.py` joins the readings.

## Licence and rights

The work made for this map is released under the MIT licence (`LICENSE`), copyright 2026
Ethan Mollick. The catalogue records, the Wikipedia descriptions, the pictures from Wikimedia
Commons, the quotations and the films the map was built from belong to their libraries,
authors, photographers and producers and keep their own terms; `NOTICE.md` says what each is
and under which terms it is used here.
