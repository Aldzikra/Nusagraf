import { useEffect, useRef, type ReactNode } from "react";
import { Link } from "react-router";
import Logo from "../../shared/Logo";
import detailImage from "./images/detail.webp";
import jelajahImage from "./images/jelajah.webp";
import petaImage from "./images/peta.webp";
import tanyaImage from "./images/tanya.webp";
import provinces from "./provinces.json";
import { startStory } from "./storyCanvas";

const INDONESIA = Object.values(provinces).join("");

const FEATURES = [
  {
    title: "Jelajahi hubungannya",
    text: "Klik satu paper, metode, atau peneliti, dan lihat semua yang terhubung dengannya.",
    link: "Buka graf",
    image: jelajahImage,
    alt: "Layar Jelajah: graf topik stunting dengan panel detail paper",
    className: "basis-full bg-slate-100",
  },
  {
    title: "Lihat daerah yang tertinggal",
    text: "Bandingkan jumlah riset antarprovinsi, lalu temukan yang masih jarang diteliti.",
    link: "Buka peta",
    image: petaImage,
    alt: "Layar Peta: jumlah riset stunting per provinsi",
    className: "flex-[1_1_440px] bg-red-50",
  },
  {
    title: "Pahami alasannya",
    text: "Tiap potensi celah punya penjelasan, riset terdekat, dan pakar yang bisa dihubungi.",
    link: "Buka celah riset",
    image: detailImage,
    alt: "Layar detail celah riset dengan skor prioritas dan alasannya",
    className: "flex-[1_1_440px] bg-amber-50",
  },
  {
    title: "Dapatkan jawaban yang bisa dicek",
    text: "Tanyakan dengan bahasa sehari-hari. Tiap kalimat menunjuk ke paper asalnya.",
    link: "Coba bertanya",
    image: tanyaImage,
    alt: "Layar Tanya: jawaban dengan tabel dan tiga sumber",
    className: "basis-full bg-emerald-50",
  },
];

const AUDIENCES = [
  {
    name: "Mahasiswa",
    need: "Mencari topik skripsi yang belum banyak dibahas, lengkap dengan bahan bacaannya.",
    question: "Apa yang masih jarang diteliti tentang stunting?",
  },
  {
    name: "Dosen dan peneliti",
    need: "Menemukan rekan dari kampus lain yang bidangnya saling melengkapi.",
    question: "Siapa yang meneliti gizi anak di NTT?",
  },
  {
    name: "Pemerintah daerah",
    need: "Melihat masalah yang belum punya cukup dasar riset di wilayahnya.",
    question: "Daerah mana yang risetnya masih kurang?",
  },
];

const FAQ = [
  {
    question: "Dari mana papernya?",
    answer:
      "Dari OpenAlex, katalog publikasi ilmiah terbuka. Nusagraf mengambil paper yang penulisnya berasal dari institusi di Indonesia.",
  },
  {
    question: "Topik apa saja yang tersedia?",
    answer:
      "Topik apa pun yang kamu tulis. Buat workspace baru, lalu Nusagraf mengumpulkan paper tentang topik itu.",
  },
  {
    question: "Apakah jawaban AI bisa salah?",
    answer:
      "Bisa. Karena itu tiap jawaban menampilkan sumbernya, supaya kamu bisa membuka papernya dan memeriksa sendiri.",
  },
  {
    question: 'Apa arti "belum ada paper"?',
    answer:
      "Artinya belum ada di data Nusagraf, bukan berarti belum pernah diteliti sama sekali. Tetap periksa literatur lain sebelum memutuskan topik.",
  },
];

const PAPER_COUNTS = [
  { label: "Machine learning", count: 120, bar: "w-[72%] bg-slate-400" },
  { label: "Data posyandu 3T", count: 36, bar: "w-[22%] bg-slate-400" },
  { label: "Keduanya", count: 0, bar: "w-[2%] bg-amber-600" },
];

const FOCUS =
  "focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-primary";
const CONTAINER = "mx-auto max-w-[1360px] px-6";
const HEADING =
  "text-[clamp(30px,3.6vw,46px)] leading-[1.12] font-bold tracking-[-0.03em] text-balance";

const Step = ({ title, children }: { title: string; children: ReactNode }) => (
  <div className="pointer-events-none flex min-h-[112vh] items-center max-[860px]:items-end max-[860px]:pb-[7vh]">
    <div className="pointer-events-auto w-full max-w-[480px] bg-white/90 py-6 max-[860px]:max-w-none max-[860px]:rounded-[14px] max-[860px]:border max-[860px]:border-slate-200 max-[860px]:bg-white max-[860px]:p-5">
      <h2 className="mb-3.5 text-[clamp(28px,3.1vw,42px)] leading-[1.15] font-bold tracking-[-0.03em] text-balance">
        {title}
      </h2>
      {children}
    </div>
  </div>
);

const PaperRow = ({ mark, title }: { mark: ReactNode; title: string }) => (
  <li className="flex gap-3.5 border-t border-slate-200 py-3 text-[15px] leading-normal">
    <span className="w-[38px] shrink-0 text-slate-500 tabular-nums">
      {mark}
    </span>
    <span className="font-medium">{title}</span>
  </li>
);

const Topic = ({ children }: { children: ReactNode }) => (
  <mark className="rounded-[5px] bg-emerald-100 px-1.5 py-px font-semibold text-emerald-800">
    {children}
  </mark>
);

const Cite = ({ children }: { children: ReactNode }) => (
  <b className="inline-block min-w-6 rounded-md bg-primary px-1.5 text-center text-[14px] leading-6 font-semibold text-white">
    {children}
  </b>
);

const LandingPage = () => {
  const storyRef = useRef<HTMLElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => startStory(canvasRef.current!, storyRef.current!), []);

  return (
    <div className="bg-white text-[17px] leading-[1.7]">
      <header
        className={`relative z-10 flex items-center gap-8 py-4 ${CONTAINER}`}
      >
        <Link
          to="/"
          className={`mr-auto flex items-center gap-2.5 text-xl font-bold tracking-[-0.01em] ${FOCUS}`}
        >
          <Logo />
          Nusagraf
        </Link>
        <a
          href="#cara"
          className={`text-[15px] font-medium hover:text-primary max-[860px]:hidden ${FOCUS}`}
        >
          Cara kerja
        </a>
        <a
          href="#fitur"
          className={`text-[15px] font-medium hover:text-primary max-[860px]:hidden ${FOCUS}`}
        >
          Fitur
        </a>
        <Link
          to="/workspaces"
          className={`inline-flex min-h-11 items-center rounded-[9px] border border-slate-300 px-[18px] text-[15px] font-semibold hover:border-slate-400 ${FOCUS}`}
        >
          Buka aplikasi
        </Link>
      </header>

      <main>
        <section ref={storyRef} className="relative -mt-[76px]">
          <div className="sticky top-0 h-screen overflow-hidden">
            <canvas
              ref={canvasRef}
              role="img"
              aria-label="Animasi: titik paper di peta Indonesia berkumpul menjadi graf topik, lalu satu celah riset ditandai"
              className="block size-full"
            />
          </div>

          <div className="relative -mt-[100vh]">
            <div className="pointer-events-none min-h-screen px-6 pt-[124px] text-center max-[860px]:pt-28">
              <h1 className="mx-auto max-w-[17ch] text-[clamp(38px,6vw,72px)] leading-[1.08] font-bold tracking-[-0.035em] text-balance">
                Temukan yang belum diteliti di Indonesia
              </h1>
              <p className="mx-auto mt-5 mb-7 max-w-[50ch] text-[clamp(17px,1.5vw,19px)] text-slate-600">
                Nusagraf memetakan paper Indonesia menjadi graf, lalu
                menunjukkan topik yang masih jarang disentuh.
              </p>
              <div className="pointer-events-auto flex flex-wrap justify-center gap-3">
                <Link
                  to="/workspaces"
                  className={`inline-flex min-h-[54px] items-center rounded-[11px] bg-primary px-7 font-semibold text-white hover:bg-primary-hover ${FOCUS}`}
                >
                  Mulai menelusuri
                </Link>
                <a
                  href="#fitur"
                  className={`inline-flex min-h-[54px] items-center rounded-[11px] border border-slate-300 bg-white px-[26px] font-semibold hover:border-slate-400 ${FOCUS}`}
                >
                  Lihat fiturnya
                </a>
              </div>
            </div>

            <div id="cara" className={CONTAINER}>
              <Step title="Paper Indonesia tersebar di mana-mana">
                <p className="text-[18px] text-slate-700">
                  Satu masalah bisa diteliti banyak kampus yang tidak saling
                  tahu. Tiga paper ini sama-sama tentang stunting, dari tiga
                  daerah berbeda.
                </p>
                <ul className="mt-[22px]">
                  <PaperRow
                    mark="2015"
                    title="Model Pengendalian Faktor Risiko Stunting pada Anak Bawah Tiga Tahun"
                  />
                  <PaperRow
                    mark="2020"
                    title="Hubungan Tingkat Pendidikan Ibu dengan Kejadian Stunting"
                  />
                  <PaperRow
                    mark="2014"
                    title="Faktor Risiko Stunting pada Balita di Sumatera"
                  />
                </ul>
              </Step>

              <Step title="Topik yang sama mempertemukannya">
                <p className="text-[18px] text-slate-700">
                  AI membaca tiap abstrak dan mengenali topiknya, lalu paper
                  dengan topik sama saling terhubung.
                </p>
                <p className="mt-[22px] rounded-[14px] border border-slate-200 bg-white p-5 text-[15px] leading-[1.9] text-slate-700">
                  Studi kasus kontrol pada 100 batita di Banyumas menemukan
                  bahwa risiko <Topic>stunting</Topic> terkait dengan{" "}
                  <Topic>penyakit infeksi</Topic>, pendapatan keluarga, dan{" "}
                  <Topic>sanitasi</Topic> lingkungan.
                </p>
              </Step>

              <Step title="Celahnya jadi kelihatan">
                <p className="text-[18px] text-slate-700">
                  Dua topik sudah punya banyak paper, tetapi belum ada yang
                  mempertemukan keduanya. Di situlah Nusagraf menandai potensi
                  celah.
                </p>
                <ul className="mt-5">
                  {PAPER_COUNTS.map(({ label, count, bar }) => (
                    <li
                      key={label}
                      className="flex items-center gap-3 py-[9px] text-[15px]"
                    >
                      <span className="w-[168px] shrink-0 font-medium">
                        {label}
                      </span>
                      <span className="flex flex-1 items-center gap-2.5">
                        <span className={`h-3 rounded ${bar}`} />
                        <b className="font-semibold">{count}</b>
                      </span>
                    </li>
                  ))}
                </ul>
                <p className="mt-2.5 text-[14px] text-slate-500">
                  Jumlah paper, angka contoh
                </p>
              </Step>

              <Step title="Tinggal bertanya">
                <p className="text-[18px] font-semibold">
                  Apa hubungan sanitasi dengan stunting?
                </p>
                <p className="text-[18px] text-slate-700">
                  Sanitasi yang buruk berhubungan dengan stunting, terutama saat
                  jamban tidak layak bertemu air minum yang tidak diolah.{" "}
                  <Cite>1</Cite> <Cite>2</Cite>
                </p>
                <ul className="mt-5">
                  <PaperRow
                    mark={<Cite>1</Cite>}
                    title="A review of child stunting determinants in Indonesia"
                  />
                  <PaperRow
                    mark={<Cite>2</Cite>}
                    title="Determinants of stunting in Indonesian children"
                  />
                </ul>
              </Step>
            </div>
          </div>
        </section>

        <section
          id="fitur"
          className="relative bg-white pt-[clamp(56px,6vw,96px)]"
        >
          <div className={CONTAINER}>
            <h2 className="mb-[clamp(28px,3.4vw,52px)] max-w-[18ch] text-[clamp(32px,4.4vw,56px)] leading-[1.12] font-bold tracking-[-0.03em] text-balance">
              Dari satu topik sampai ide risetmu
            </h2>
            <div className="flex flex-wrap gap-5">
              {FEATURES.map((feature) => (
                <article
                  key={feature.title}
                  className={`flex min-w-0 flex-col overflow-hidden rounded-[22px] px-[clamp(20px,3vw,44px)] pt-[clamp(24px,3vw,44px)] ${feature.className}`}
                >
                  <h3 className="mb-2.5 text-[clamp(24px,2.4vw,32px)] leading-[1.2] font-semibold tracking-[-0.02em]">
                    {feature.title}
                  </h3>
                  <p className="max-w-[52ch] text-[18px] text-slate-600">
                    {feature.text}
                  </p>
                  <Link
                    to="/workspaces"
                    className={`mt-1.5 mb-6 inline-flex min-h-11 items-center self-start text-base font-semibold underline underline-offset-4 hover:text-primary ${FOCUS}`}
                  >
                    {feature.link}
                  </Link>
                  <img
                    src={feature.image}
                    alt={feature.alt}
                    loading="lazy"
                    className="landing-rise mt-auto aspect-[1360/850] w-full rounded-t-xl border border-b-0 border-slate-200 bg-white"
                  />
                </article>
              ))}
            </div>
            <p className="mt-5 text-[14px] text-slate-500">
              Tampilan memakai data contoh.
            </p>
          </div>
        </section>

        <section className="bg-white py-[clamp(64px,7vw,112px)]">
          <div className={CONTAINER}>
            <h2 className={`mb-[clamp(28px,3vw,44px)] ${HEADING}`}>
              Mulai dari pertanyaanmu
            </h2>
            <div className="flex flex-wrap gap-5">
              {AUDIENCES.map(({ name, need, question }) => (
                <Link
                  key={name}
                  to="/workspaces"
                  className={`flex flex-[1_1_300px] flex-col gap-2.5 rounded-[18px] border border-slate-200 p-7 hover:border-slate-400 ${FOCUS}`}
                >
                  <span className="text-[22px] font-semibold tracking-[-0.015em]">
                    {name}
                  </span>
                  <span className="text-slate-600">{need}</span>
                  <span className="mt-auto rounded-xl bg-slate-100 px-4 py-3.5 text-base leading-normal font-medium">
                    {question}
                  </span>
                </Link>
              ))}
            </div>
          </div>
        </section>

        <section className="bg-slate-100 py-[clamp(56px,6vw,96px)]">
          <div className={`flex flex-wrap gap-x-20 gap-y-6 ${CONTAINER}`}>
            <h2 className={`flex-[1_1_300px] ${HEADING}`}>
              Yang sering ditanyakan
            </h2>
            <div className="min-w-0 flex-[2_1_480px]">
              {FAQ.map(({ question, answer }) => (
                <details key={question} className="border-t border-slate-300">
                  <summary
                    className={`cursor-pointer py-5 text-[18px] font-semibold ${FOCUS}`}
                  >
                    {question}
                  </summary>
                  <p className="mb-[22px] max-w-[64ch] text-slate-600">
                    {answer}
                  </p>
                </details>
              ))}
            </div>
          </div>
        </section>

        <section className="relative overflow-hidden bg-primary px-6 py-[clamp(80px,10vw,150px)] text-center text-white">
          <svg
            viewBox="0 15 793 300"
            aria-hidden="true"
            className="absolute top-1/2 left-1/2 w-[max(1100px,96%)] max-w-none -translate-1/2"
          >
            <path d={INDONESIA} className="fill-primary-hover" />
          </svg>
          <h2 className="relative mx-auto mb-8 max-w-[16ch] text-[clamp(36px,5.4vw,68px)] leading-[1.08] font-bold tracking-[-0.035em] text-balance">
            Mulai dari satu topik
          </h2>
          <Link
            to="/workspaces"
            className="relative inline-flex min-h-[54px] items-center rounded-[11px] bg-white px-7 font-semibold text-primary-active focus-visible:outline-2 focus-visible:outline-offset-3 focus-visible:outline-white"
          >
            Buka Nusagraf
          </Link>
        </section>
      </main>

      <footer
        className={`flex flex-wrap justify-between gap-x-8 gap-y-3 py-8 text-[14px] text-slate-600 ${CONTAINER}`}
      >
        <span className="font-semibold text-slate-900">Nusagraf</span>
        <span>Data paper dari OpenAlex. Peta dari svg-maps, CC BY 4.0.</span>
      </footer>
    </div>
  );
};

export default LandingPage;
