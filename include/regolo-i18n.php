<?php
/*
 * Template del Regolo Ostetrico Digitale per le versioni tradotte (EN / FIL).
 * Pagine riservate: raggiungibili solo tramite URL condiviso.
 * - noindex/nofollow, nessun hreflang, nessun collegamento con la pagina italiana
 * - non presenti nella sitemap
 * - senza il pulsante "versione completa"
 * Uso: impostare $regoloLang = 'en' | 'fil' e includere questo file.
 */
if (!isset($regoloLang)) {
  http_response_code(404);
  exit;
}

$regoloTranslations = [
  'en' => [
    'htmlLang'    => 'en',
    'ogLocale'    => 'en_GB',
    'path'        => '/en/pregnancy-wheel',
    'title'       => 'Pregnancy Wheel - Bahai Arugaan Ni Maria',
    'description' => 'Digital pregnancy wheel by Bahai Arugaan Ni Maria: calculate your due date and the key stages of your pregnancy.',
    'h1'          => 'The digital pregnancy wheel',
    'intro'       => 'Turn the wheel or fill in any of the fields below:<br>the others update automatically.',
    'instruction' => 'First day of your last menstrual period:',
    'h2'          => 'The stages of your pregnancy',
    'dueDate'     => 'Estimated due date:',
    'currentWeeks' => 'You are currently at:',
    'weeksUnit'   => 'weeks',
    'daysUnit'    => 'days',
    'calculate'   => 'Calculate',
    'pickDate'    => 'Select a date',
    'week37'      => 'Start of week 37 (full term):',
    'week42'      => 'Start of week 42:',
    'weight'      => 'Estimated baby weight today:',
    'weightNote'  => 'Indicative value based on the Hadlock growth charts (50th percentile). Only an ultrasound can estimate your baby’s actual weight.',
    'firstScan'   => 'First trimester scan:',
    'morphoScan'  => 'Anatomy scan:',
    'fetalCheck'  => 'Fetal presentation check:',
    'altOuter'    => 'Pregnancy wheel - months',
    'altInner'    => 'Pregnancy wheel - details',
    'langLabel'   => 'Language',
  ],
  'fil' => [
    'htmlLang'    => 'fil',
    'ogLocale'    => 'fil_PH',
    'path'        => '/fil/gulong-ng-pagbubuntis',
    'title'       => 'Pregnancy Wheel - Bahai Arugaan Ni Maria',
    'description' => 'Digital pregnancy wheel ng Bahai Arugaan Ni Maria: kalkulahin ang iyong due date at ang mahahalagang yugto ng iyong pagbubuntis.',
    'h1'          => 'Ang digital na pregnancy wheel',
    'intro'       => 'Paikutin ang wheel o punan ang alinman sa mga field sa ibaba:<br>awtomatikong mag-a-update ang iba.',
    'instruction' => 'Unang araw ng iyong huling regla:',
    'h2'          => 'Ang mga yugto ng iyong pagbubuntis',
    'dueDate'     => 'Tinatayang petsa ng panganganak (due date):',
    'currentWeeks' => 'Sa kasalukuyan, ikaw ay nasa:',
    'weeksUnit'   => 'linggo',
    'daysUnit'    => 'araw',
    'calculate'   => 'Kalkulahin',
    'pickDate'    => 'Pumili ng petsa',
    'week37'      => 'Simula ng ika-37 linggo (full term):',
    'week42'      => 'Simula ng ika-42 linggo:',
    'weight'      => 'Tinatayang timbang ng sanggol ngayon:',
    'weightNote'  => 'Tinatayang halaga batay sa Hadlock growth chart (50th percentile). Ultrasound lamang ang makapagbibigay ng aktuwal na timbang ng iyong sanggol.',
    'firstScan'   => 'Ultrasound sa unang trimester:',
    'morphoScan'  => 'Anatomy scan (morphology ultrasound):',
    'fetalCheck'  => 'Pagsusuri sa posisyon ng sanggol:',
    'altOuter'    => 'Pregnancy wheel - mga buwan',
    'altInner'    => 'Pregnancy wheel - mga detalye',
    'langLabel'   => 'Wika',
  ],
];

$t = $regoloTranslations[$regoloLang];
$pageUrl = 'https://ostetricasilviabuzzoni.it' . $t['path'];
?>
<!DOCTYPE html>
<html lang="<?= $t['htmlLang'] ?>">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="noindex, nofollow">
  <meta property="og:title" content="<?= htmlspecialchars($t['title']) ?>">
  <meta property="og:description" content="<?= htmlspecialchars($t['description']) ?>">
  <meta property="og:image" content="https://ostetricasilviabuzzoni.it/assets/img/bam/og-image.jpg?v=<?= @filemtime(__DIR__ . '/../assets/img/bam/og-image.jpg') ?>">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Bahai Arugaan Ni Maria - A Bumi Sehat Birthing Manger">
  <meta name="twitter:card" content="summary_large_image">
  <meta property="og:url" content="<?= $pageUrl ?>">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="<?= $t['ogLocale'] ?>">
  <meta name="description" content="<?= htmlspecialchars($t['description']) ?>">
  <!-- Icone Bahai Arugaan Ni Maria: favicon, app sulla schermata home (Android / iPhone) -->
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/img/bam/favicon-32.png">
  <link rel="icon" type="image/png" sizes="48x48" href="/assets/img/bam/favicon-48.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/img/bam/icon-180.png">
  <link rel="manifest" href="/<?= $regoloLang ?>/manifest.json">
  <meta name="apple-mobile-web-app-title" content="Pregnancy Wheel">
  <meta name="application-name" content="Pregnancy Wheel">
  <meta name="theme-color" content="#722A82">
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet"
    integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous">
  <link rel="stylesheet" href="/assets/css/style.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/flatpickr/dist/flatpickr.min.css">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300..800;1,300..800&family=Ubuntu:ital,wght@0,300;0,400;0,500;0,700;1,300;1,400;1,500;1,700&display=swap" rel="stylesheet">
  <title><?= htmlspecialchars($t['title']) ?></title>
  <?php include __DIR__ . '/../modules/cookie-banner/cookie-banner.php'; ?>
  <!-- Palette Bahai Arugaan Ni Maria: valida solo per le versioni EN / FIL -->
  <style>
    body.bam-wheel {
      --main: #211D1E;
      --bam-dark: #722A82;
      --bam-light: #976BA4;
      --bam-text: #211D1E;
      background: #ffffff;
    }

    .bam-wheel .regolo {
      background: linear-gradient(180deg, color-mix(in srgb, var(--bam-light) 35%, #ffffff), #ffffff);
    }

    .bam-wheel .bam-logo {
      width: 280px;
      max-width: 75%;
      height: auto;
    }

    .bam-wheel .title,
    .bam-wheel .regolo-title {
      color: var(--bam-dark);
    }

    .bam-wheel .regolo-text,
    .bam-wheel .regolo-result,
    .bam-wheel .flatpickr-input {
      color: var(--bam-text);
    }

    .bam-wheel .regolo-lang-switch a {
      border-color: var(--bam-dark);
      color: var(--bam-dark);
    }

    .bam-wheel .regolo-lang-switch a.active {
      background-color: var(--bam-dark);
      color: #ffffff;
    }

    .bam-wheel .bam-field {
      width: 100%;
      max-width: 440px;
      margin-bottom: 12px;
      padding: 12px 20px;
      background: rgba(255, 255, 255, 0.7);
      border-left: 4px solid var(--bam-dark);
      border-radius: 14px;
      box-shadow: 0 2px 8px rgba(33, 29, 30, 0.08);
    }

    .bam-wheel .bam-field label {
      display: block;
      margin-bottom: 6px;
    }

    .bam-wheel .bam-input {
      width: 100%;
      padding: 6px 12px;
      border: 1px solid var(--bam-light);
      border-radius: 20px;
      background: #ffffff;
      color: var(--bam-text);
      font-size: 18px;
      font-weight: 700;
      text-align: center;
      cursor: pointer;
    }

    .bam-wheel .bam-input::placeholder {
      color: var(--bam-light);
      font-weight: 500;
    }

    .bam-wheel .bam-input:focus {
      outline: 2px solid var(--bam-dark);
      outline-offset: 1px;
    }

    .bam-wheel .bam-weeks {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      gap: 8px;
    }

    .bam-wheel .bam-weeks .regolo-text {
      margin: 0;
    }

    .bam-wheel .bam-number {
      width: 70px;
      cursor: text;
    }

    .bam-wheel .bam-btn {
      padding: 6px 18px;
      border: none;
      border-radius: 20px;
      background: var(--bam-dark);
      color: #ffffff;
      font-weight: 700;
      transition: background-color 0.2s;
    }

    .bam-wheel .bam-btn:hover,
    .bam-wheel .bam-btn:focus-visible {
      background: var(--bam-light);
    }

    .bam-wheel .bam-weight-value {
      color: var(--bam-dark);
      font-size: 22px;
      font-weight: 700;
    }

    .bam-wheel .bam-weight-detail {
      color: var(--bam-text);
      font-size: 14px;
    }

    .bam-wheel .bam-weight-note {
      color: var(--bam-text);
      font-size: 12px;
      opacity: 0.75;
    }

    .bam-wheel .inner-circle {
      touch-action: none;
    }

    .bam-wheel .inner-circle.is-animating {
      transition: transform 0.6s cubic-bezier(0.22, 1, 0.36, 1);
    }

    .bam-wheel .flatpickr-day.selected,
    .bam-wheel .flatpickr-day.selected:hover {
      background: var(--bam-dark);
      border-color: var(--bam-dark);
    }
  </style>
</head>

<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-1RH0YQGVRW"></script>
<script>
  window.dataLayer = window.dataLayer || [];

  function gtag() {
    dataLayer.push(arguments);
  }
  gtag('js', new Date());

  gtag('config', 'G-1RH0YQGVRW');
</script>

<body class="bam-wheel">

  <section class="container-fluid regolo">
    <div class="container-fluid d-flex flex-column align-items-center justify-content-center">

      <img src="/assets/img/bam-logo-hd.webp?v=<?= @filemtime(__DIR__ . '/../assets/img/bam-logo-hd.webp') ?>" class="bam-logo mt-4" width="1469" height="759" alt="Bahai Arugaan Ni Maria - A Bumi Sehat Birthing Manger">

      <!-- Selettore lingua: solo EN / FIL -->
      <nav class="regolo-lang-switch mt-4" aria-label="<?= $t['langLabel'] ?>">
        <a href="/en/pregnancy-wheel" lang="en" <?= $regoloLang === 'en' ? 'class="active" aria-current="page"' : '' ?>>English</a>
        <a href="/fil/gulong-ng-pagbubuntis" lang="fil" <?= $regoloLang === 'fil' ? 'class="active" aria-current="page"' : '' ?>>Filipino</a>
      </nav>

      <h1 class="title my-5"><?= $t['h1'] ?></h1>
      <div class="d-flex flex-column flex-lg-row align-items-center justify-content-center w-100 mb-5">
        <div class="col-lg-6 mb-3 mb-lg-0 d-flex flex-column align-items-center justify-content-center wheel-container">
          <!-- Regolo digitale interattivo -->
          <?php
          // ?v=data di modifica: il browser ricarica le SVG quando vengono rigenerate
          $svgDir = __DIR__ . '/../assets/img/regolo-i18n/';
          $outerSvg = 'regolo-outside-' . $regoloLang . '.svg';
          $innerSvg = 'regolo-inside-' . $regoloLang . '.svg';
          ?>
          <img src="/assets/img/regolo-i18n/<?= $outerSvg ?>?v=<?= @filemtime($svgDir . $outerSvg) ?>" class="img-fluid outer-circle" alt="<?= $t['altOuter'] ?>">
          <img src="/assets/img/regolo-i18n/<?= $innerSvg ?>?v=<?= @filemtime($svgDir . $innerSvg) ?>" class="img-fluid inner-circle" alt="<?= $t['altInner'] ?>" id="innerCircle" draggable="false">
        </div>

        <div class="col-lg-6 d-flex flex-column align-items-center justify-content-center text-center" id="resultContainer">
          <p class="regolo-text mb-3"><?= $t['intro'] ?></p>

          <!-- Tre punti di partenza per il calcolo, sempre sincronizzati -->
          <div class="bam-field">
            <label class="regolo-text" for="data-output"><?= $t['instruction'] ?></label>
            <input type="text" id="data-output" class="bam-input" placeholder="<?= $t['pickDate'] ?>" readonly>
          </div>
          <div class="bam-field">
            <label class="regolo-text" for="dueDateInput"><?= $t['dueDate'] ?></label>
            <input type="text" id="dueDateInput" class="bam-input" placeholder="<?= $t['pickDate'] ?>" readonly>
          </div>
          <form class="bam-field" id="weeksForm">
            <label class="regolo-text" for="inputWeeks"><?= $t['currentWeeks'] ?></label>
            <div class="bam-weeks">
              <input type="number" id="inputWeeks" class="bam-input bam-number" placeholder="0" min="0" max="44" inputmode="numeric" aria-label="<?= $t['weeksUnit'] ?>">
              <span class="regolo-text"><?= $t['weeksUnit'] ?> +</span>
              <input type="number" id="inputDays" class="bam-input bam-number" placeholder="0" min="0" max="6" inputmode="numeric" aria-label="<?= $t['daysUnit'] ?>">
              <span class="regolo-text"><?= $t['daysUnit'] ?></span>
              <button type="submit" class="bam-btn"><?= $t['calculate'] ?></button>
            </div>
          </form>

          <!-- Peso fetale stimato in base all'età gestazionale di oggi -->
          <div class="bam-field bam-weight">
            <p class="regolo-text mb-1"><?= $t['weight'] ?></p>
            <p class="bam-weight-value mb-1" id="weightValue">–</p>
            <p class="bam-weight-detail mb-2" id="weightDetail"></p>
            <p class="bam-weight-note mb-0"><?= $t['weightNote'] ?></p>
          </div>

          <h2 class="text-center regolo-title mt-4 mb-3"><?= $t['h2'] ?></h2>
          <div class="regolo-results">
            <p class="regolo-text"><?= $t['firstScan'] ?><br><span id="firstTrimesterScan" class="regolo-result"></span></p>
            <p class="regolo-text"><?= $t['morphoScan'] ?><br><span id="morphologicalScan" class="regolo-result"></span></p>
            <p class="regolo-text"><?= $t['fetalCheck'] ?><br><span id="fetalPresentationControl" class="regolo-result"></span></p>
            <p class="regolo-text"><?= $t['week37'] ?><br><span id="week37" class="regolo-result"></span></p>
            <p class="regolo-text"><?= $t['week42'] ?><br><span id="week42" class="regolo-result"></span></p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"
    integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz"
    crossorigin="anonymous"></script>
  <script src="https://cdn.jsdelivr.net/npm/flatpickr"></script>
  <script src="/assets/js/regolo-bam.js?v=<?= @filemtime(__DIR__ . '/../assets/js/regolo-bam.js') ?>"></script>

</body>

</html>
