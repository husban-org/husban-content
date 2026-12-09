# husban-content

Public articles for the Husban app. The app reads this repo online, so a file added here shows up in the app without any rebuild.

## Add an article

1. Upload the picture(s) to `images/<article-name>/` (one folder per article).
2. Upload the article as `articles/<article-name>.md` (copy `articles/_template.md`).
3. After the change reaches `main`, GitHub Actions rebuilds `index.json`. The app shows the article after Pages publishes the index.

## Header (top of each .md)

    ---
    title: Article title
    english: English title (optional)
    tagline: One line summary
    category: Category name in Bangla (new name makes a new category)
    icon: Material Symbols icon name, for example edit_note
    cover: images/<article-name>/cover.jpg
    date: 2026-12-08
    ---

## Writing rules

* `##` and `###` for headings, blank line between paragraphs.
* `**bold**`, `*italic*`, `[text](link)`.
* A line starting with `ar: ` is shown as Arabic (Quran font).
* `>` for a quote, `-` for a list, `1.` for a numbered list.
* Images: `![description](images/<article-name>/file.jpg)`.

## Change a picture

Upload a new file with the same name into the same image folder. The app picks it up.

## Do not edit

`index.json` is generated. A file name starting with `_` is ignored. Keep `.nojekyll` at the root so Pages serves each Markdown file at the URL listed in the index.
