# NAMI (SPa): პროექტის გადაცემა
(შედგენილია მხოლოდ repo-დან: კოდი, README.md, HANDOFF.md, CLAUDE.md და git ისტორია. 18.12.2026.)

## 0. პროექტის ბარათი
- **Repo:** `easyvibesuxui-sketch/SPa`, მთავარი ბრენჩი `claude/batumi-spa-redesign-szk3ev` (HEAD `9b913ae`, 44 commit, 26.08–11.12.2026). ეს ბრენჩი repo-ს default-იცაა.
- **მეორე ბრენჩი:** `claude/spa-website-description-9bmen4` (HEAD `0579947`, 37 commit). ის მთლიანად შედის მთავარ ბრენჩში და მასზე 7 commit-ით უკანაა (`e88bdae`-დან `9b913ae`-მდე). ცალკე ნამუშევარი მასზე არ არის. რატომ შეიქმნა, უცნობია.
- **PR:** არ არის (`git ls-remote`-ში `refs/pull/*` არ ჩანს).
- **Live:** https://easyvibesuxui-sketch.github.io/SPa/ (CLAUDE.md, HANDOFF.md; GitHub Pages ბრენჩის root-იდან; curl 200). Preview Artifact: https://claude.ai/code/artifact/ec037096-8325-4c3d-b0c5-0d92fd93ba40 (CLAUDE.md: ეს ბმული კლიენტს აქვს, ახალ URL-ზე არ უნდა გამოქვეყნდეს). დეკემბრის ორი Paperclip commit-ის შემდეგ Artifact განახლდა თუ არა, უცნობია.
- **დიზაინის ასლი:** `/opt/projects/knowledge/artifacts/client-sites/nami-bathhouse/index.html` (სათაური „NAMI Bathhouse“, ერთი ~5,9 MB ფაილი). ჰგავს `tools/build_artifact.py`-ის ერთფაილიან preview-ს (`nami.html`). მხოლოდ მინიშნებაა, ფაქტები იქიდან არ არის აღებული.
- **Stack:** სტატიკური HTML + CSS + vanilla JS, framework-ის, build-ის და dependency-ის გარეშე. წყლის ეფექტი WebGL shader-ია. ფონტები Google Fonts-იდან: Cormorant Garamond, Inter, Noto Serif Georgian, Noto Sans Georgian. სხვა ყველაფერი ლოკალურია.
- **გაშვება:** `npx http-server -p 8099 .` ან `python3 -m http.server 8099`. Deploy: push მთავარ ბრენჩზე (Pages: Deploy from a branch, `/ (root)`, `.nojekyll`), საიტი ~1 წუთში ახლდება. Preview: `python3 tools/build_artifact.py` → `nami.html` (gitignored). ავტომატური ტესტები არ არის.

## 1. მიზანი
README-ის მიხედვით: vabali spa Berlin-ის (https://www.vabali.de/en/berlin/) კონცეპტუალური რედიზაინი. კონტენტის სტრუქტურა იგივე რჩება: საუნები, აუზები, პროცედურები, რესტორანი, ბილეთები, სამუშაო საათები, ვაუჩერები, მდებარეობა. დანარჩენი ახალია: სახელი NAMI („ნამი“, ცვარი), ლოგო, ადგილი (გოდერძის უღელტეხილი, 2025 მ, ბათუმიდან 95 კმ), არტ-დირექშენი და მოძრაობა. იდეა: სიმშვიდე, ინტიმურობა და ჩუმი ეროტიკული მუხტი; აბანო მხოლოდ სრულწლოვნებისთვისაა. ბიზნესის ყველა მონაცემი (მისამართი, ტელეფონი, ელფოსტა, ფასები) გამოგონილია. კლიენტი ვინ არის და საიტი რეალურ ბიზნესზე გადავა თუ არა, უცნობია.

## 2. რა გაკეთდა
სექციები (`id`): Hero „STEAM / SALT / SKIN“ (`top`) · Marquee · Intro (`intro`) · The House (`house`) · Rituals, ჰორიზონტალური pinned სქროლი, 6 ბარათი (`rituals`) · Water, 4 ტემპერატურა (`water`) · Touch, პროცედურების სია კურსორის preview-თი (`touch`) · After Dark 18+ (`nocturne`) · Table (`table`) · Hours & Tickets (`tickets`) · ვაუჩერების marquee · The Road Up, სქროლზე დახატული რუკა (`find`) · footer.
ფაილები: `index.html` (457 ხაზი), `assets/css/style.css` (619), `assets/js/main.js` (821), `assets/img/photos/` (14 JPEG: 11 მოწოდებული, 3 Kling-ით გენერირებული), `assets/img/steam/` (120 WebP, ფონის ფილმი), `assets/img/route/` (64 WebP, რუკა), `tools/film.py`, `tools/build_artifact.py`, `assets/video/README.md`.
ეტაპები:
- 26.08: პირველი ვერსია (`2e10809`), მოწოდებული ფოტოები და After Dark (`3e4b643`, `1ce975a`), რუკა სქროლზე (`6877e73`), ნომრები და ყვირილა ლეიბლები მოიხსნა (`8f8bec1`).
- 26–27.08: GitHub Pages (`38b6491`, `d233a91`), მეტი ჰაერი (`1da0e63`), რბილი გადასვლა რუკაზე (`f78dfdb`, `438fc69`).
- 02.09: deploy workflow-ის მცდელობები და უარი (`b43bc8e`…`0622056`). ფონის ფილმი ჯერ ოთახის ფოტოებიდან (`a7dcb4d`), მერე საუნის კლიპის ზედა ზოლიდან (`417c56a`). HANDOFF.md (`3ddcddc`).
- 02–03.09: წვეთებიანი მინა შეიცვალა WebGL წყლის ზედაპირით (`d31d96e`, `9b8ba3d`).
- 23.09: ბოლო სამი Unsplash ფოტო შეიცვალა Kling-ის კადრებით (`4af2b73`). 25.09: სექციების ფოტო-ფონები მოიხსნა, ერთადერთი ფონი ფილმია (`a1fd1af`).
- 23–28.11: ტელეფონზე Water-ის ჩარჩოები გასწორდა (`4d1aed5`), Hero-ს strapline ტაბლეტზე აღარ ედება სიტყვა SKIN-ს (`9d5d0d3`).
- 08.12: ფუტერში ავტორის credit ბმული (`c848f67`, Paperclip). 11.12: ქართული ტექსტი Noto Serif/Sans Georgian-ით, AIL-87 (`9b913ae`).

## 3. გადაწყვეტილებები
- ავტოპლეი არ არის (კლიენტის წესი „rule no autoplay“, HANDOFF §7). გვერდზე `<video>` საერთოდ არ არის; კადრს სქროლის პოზიცია ირჩევს.
- ორდინალური ნომრები (01/02/03) არ არის, micro-label-ები დიდი ასოებით არ იწერება. ორივე წესი კლიენტისგან მოვიდა („01 02 03 და მსგავსი … არ მინდა“).
- ერთადერთი ფონი ფილმია. სექციების ფოტო-ფონები მოიხსნა, კლიენტის სიტყვებით ისინი „cover the main background far too much“. HANDOFF ითხოვს, რომ არ დაბრუნდეს.
- თეთრი სივრცე ერთხელ გაიზარდა კლიენტის შენიშვნით („მეტი ჰაერი“). ამისთვის მხოლოდ `--gut` და `--pad` იცვლება.
- რუკაზე მკვეთრი გადასვლა ორჯერ დაიწუნეს, ამიტომ რუკა blur-ით და fade-ით შემოდის.
- ფონის ფილმზე საუნის კლიპის მხოლოდ ზედა მესამედია (`BAND = 0.345`), რადგან საჯარო გვერდზე მხოლოდ ეს ნაწილი ჯდება. წესი: ჩამოჭერი ის, რაც გვერდზე უნდა იყოს, და ზედმეტს ბლერით ნუ დაფარავ. პირველი, ექსპლიციტური კლიპის ვერსია უარყოფილია.
- Deploy workflow არ უნდა დაემატოს: repo-ში marketplace actions დაბლოკილია (`startup_failure`). Pages ბრენჩიდან მუშაობს.
- ყველა სურათი ლოკალურია, hotlink არ არის. ქართული ტექსტი მხოლოდ სამ ადგილასაა (ნიშანი `ნამი`, loader, hero) ხელმოწერის სახით.
- ტექსტის ხმა: მოკლე წინადადებები, კონკრეტული სიტყვები, ეროტიკა მხოლოდ მინიშნებით.

## 4. ტექნიკური დეტალები
- `main.js`-ში ერთი rAF loop მართავს ყველა მოდულს. Smooth scroll (lenis-lite) ნამდვილ `window.scrollTo`-ს იძახებს, რომ `position:sticky` იმუშაოს (`ease 0.088`; touch-ზე და reduced-motion-ზე გამორთულია). Parallax (`[data-parallax]`) ჩარჩოს შიგნით შვილ ელემენტს ამოძრავებს. სხვა მოდულები: Rituals-ის pinned track, reveal-ები IntersectionObserver-ით, კურსორი, marquee სქროლის სიჩქარით, მენიუ (Escape ხურავს), video slot-ები `VIDEOS = { hero:'', dark:'' }` (ორივე ცარიელია).
- ფონის ფილმი: `position:fixed` canvas, 120 კადრი 960×540; `F.cur = lerp(F.cur, fp*(count-1), 0.12)`. 760px-ზე ვიწრო ეკრანზე ყოველი მეორე კადრი იტვირთება. DPR მაქსიმუმ 1,5. Canvas ნელა zoom-out-ს აკეთებს 1,14-დან.
- რუკა: სექცია 340vh, sticky; პროგრესი კადრის ინდექსია. 95 კმ-ის მრიცხველი და ეტაპები Batumi · Khulo · Goderdzi (`data-at="0.04|0.52|0.88"`). კადრები 1,5 ეკრანით ადრე იტვირთება.
- წყალი: ერთი GLSL shader, ორი pass. `#waterCanvas` ფილმს ღუნავს (refraction), `#waterLight` (`z-index:88`, `mix-blend-mode:soft-light`) მხოლოდ სინათლეს ხატავს. 14 რგოლი ring buffer-ში, 300 px/წმ, ~3 წმ. საჭიროა `OES_standard_derivatives`; WebGL-ის გარეშე ან reduced-motion-ზე ეფექტი ითიშება.
- Tokens: `--ink #0B0908`, `--walnut #1C1411`, `--clay #3A2C23`, `--sand #C7B49C`, `--cream #F2ECE4`, `--amber #E0A469` (ერთადერთი აქცენტი), `--olive #4E5340`, `--pad clamp(22px,7vw,140px)`, `--gut clamp(52px,8vw,150px)`, `--ease cubic-bezier(.19,1,.22,1)`.
- Breakpoint-ები: 1180, 860, 560px; ცალკე `hover:hover` და `prefers-reduced-motion`.
- ცნობილი ხაფანგები (HANDOFF §12): `clip-path` + IntersectionObserver ერთად არ მუშაობს (reveal ახლა pseudo-element-ის curtain-ია); regex-ით CSS სელექტორის წაშლამ საერთო ბლოკი გააფუჭა; `mix-blend-mode:difference` header-ზე ნათელ ფონზე ქრება; `build_artifact.py`-ში მასივები `json.dumps()`-ით იწერება და არა `repr()`-ით.
- ფილმის აწყობა: `ffmpeg -i clip.mp4 -t 20 -vf "fps=6" -frames:v 120 -q:v 2 raw/f-%03d.jpg`, მერე `python3 tools/film.py raw`. რუკის კადრები: `fps=8,scale=1100:-2`, WebP q62, `R.count`.
- Backend არ არის. Accessibility: landmarks, skip link, focus-visible, `aria-expanded` / `aria-hidden` მენიუზე, სრული reduced-motion გზა.

## 5. რა დარჩა
- ბიზნესის მონაცემები (მისამართი, ტელეფონი, ელფოსტა, ფასები ₾-ში) placeholder-ია. რეალური მონაცემები უცნობია.
- Hero-ს და After Dark-ის ვიდეოები არ არის: `VIDEOS` ცარიელია, `assets/video/`-ში მხოლოდ README-ა.
- საწყისი კლიპები (საუნა, რუკა) repo-ში არ არის. სად ინახება, უცნობია.
- README-ში დარჩა ძველი აღწერა („condensation layer“, გამჭვირვალე სექციები, თავისი სურათები hero-ზე და After Dark-ზე), რომელიც `a1fd1af`-ის შემდეგ აღარ შეესაბამება კოდს.
- HANDOFF-ის ციფრები ნაწილობრივ ძველია (ფაილების ხაზები; „11 supplied JPEGs“, ფაილი კი 14-ია). CSS-ის `scale(1.16)` და JS-ის `1.14` არ ემთხვევა ერთმანეთს (HANDOFF-ის თქმით უვნებელია).

## 6. ტერმინები
NAMI / ნამი: საიტის გამოგონილი ბრენდი, „ცვარი“. vabali spa: ბერლინის სპა, რედიზაინის წყარო. Aufguss: საუნაში ცხელ ქვებზე წყლის დასხმის რიტუალი. Hammam: თურქული აბანო. Textile-free: სივრცე, სადაც ტანსაცმლით არ შედიან. Frame-scrub: კლიპი კადრებადაა დაჭრილი და კადრს სქროლი ირჩევს. Refraction: გარდატეხა, გამოსახულება წყლის ქვეშ იღუნება. Ring buffer: ფიქსირებული ზომის სია, ახალი ელემენტი უძველესს ცვლის. Artifact: claude.ai-ის ერთფაილიანი preview ბმული. Lenis: smooth scroll-ის ბიბლიოთეკა; აქ მისი მსგავსი ხელით არის დაწერილი.
