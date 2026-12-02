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
    'title'       => 'Digital Pregnancy Wheel - Midwife Silvia Buzzoni',
    'description' => 'Digital pregnancy wheel by Silvia Buzzoni, independent midwife in Ferrara: calculate your due date and the key stages of your pregnancy.',
    'h1'          => 'The digital pregnancy wheel',
    'instruction' => 'Turn the wheel or select the date of the<br>first day of your last menstrual period:',
    'h2'          => 'The stages of your pregnancy',
    'dueDate'     => 'Estimated due date:',
    'currentWeeks' => 'You are currently at:',
    'week37'      => 'Start of week 37:',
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
    'title'       => 'Digital Pregnancy Wheel - Midwife Silvia Buzzoni',
    'description' => 'Digital pregnancy wheel ni Silvia Buzzoni, midwife sa Ferrara: kalkulahin ang iyong due date at ang mahahalagang yugto ng iyong pagbubuntis.',
    'h1'          => 'Ang digital na pregnancy wheel',
    'instruction' => 'Paikutin ang wheel o piliin ang petsa ng<br>unang araw ng iyong huling regla:',
    'h2'          => 'Ang mga yugto ng iyong pagbubuntis',
    'dueDate'     => 'Tinatayang petsa ng panganganak (due date):',
    'currentWeeks' => 'Sa kasalukuyan, ikaw ay nasa:',
    'week37'      => 'Simula ng ika-37 linggo:',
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
  <meta property="og:image" content="https://ostetricasilviabuzzoni.it/assets/img/favicon.webp">
  <meta property="og:url" content="<?= $pageUrl ?>">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="<?= $t['ogLocale'] ?>">
  <meta name="description" content="<?= htmlspecialchars($t['description']) ?>">
  <link rel="icon" type="image/x-icon" href="/assets/img/favicon.webp">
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
          <p class="regolo-text"><?= $t['instruction'] ?><br><input type="text" id="data-output" class="regolo-result text-center" readonly></p>
          <h2 class="text-center regolo-title mb-3"><?= $t['h2'] ?></h2>
          <div class="regolo-results">
            <p class="regolo-text"><?= $t['dueDate'] ?><br><span id="dueDate" class="regolo-result"></span></p>
            <p class="regolo-text"><?= $t['currentWeeks'] ?><br><span id="currentWeeks" class="regolo-result"></span></p>
            <p class="regolo-text"><?= $t['week37'] ?><br><span id="week37" class="regolo-result"></span></p>
            <p class="regolo-text"><?= $t['firstScan'] ?><br><span id="firstTrimesterScan" class="regolo-result"></span></p>
            <p class="regolo-text"><?= $t['morphoScan'] ?><br><span id="morphologicalScan" class="regolo-result"></span></p>
            <p class="regolo-text"><?= $t['fetalCheck'] ?><br><span id="fetalPresentationControl" class="regolo-result"></span></p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"
    integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz"
    crossorigin="anonymous"></script>
  <script src="https://cdn.jsdelivr.net/npm/flatpickr"></script>
  <script src="/assets/js/regolo-digitale.js"></script>

</body>

</html>
