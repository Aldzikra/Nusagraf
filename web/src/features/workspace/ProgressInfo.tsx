import type { Progress } from "./api";

const describe = (progress: Progress) => {
  switch (progress.status) {
    case "preparing":
      return progress.papers === 0
        ? "Mengumpulkan paper..."
        : `Membaca paper: ${progress.extracted} dari ${progress.papers}`;
    case "analyzing":
      return "Menghitung celah riset, sekitar 5 sampai 10 menit";
    case "ready":
      return `Siap, ${progress.papers} paper`;
    case "failed":
      return "Gagal disiapkan. Coba buat workspace baru dengan topik yang sama.";
  }
};

const ProgressInfo = ({ progress }: { progress: Progress }) => {
  const percent = progress.papers
    ? (progress.extracted / progress.papers) * 100
    : 0;

  return (
    <div className="space-y-2">
      <p className="text-sm text-slate-700">{describe(progress)}</p>
      {progress.status === "preparing" && (
        <div className="h-1.5 overflow-hidden rounded-full bg-slate-100">
          <div
            className="h-full bg-primary transition-all"
            style={{ width: `${percent}%` }}
          />
        </div>
      )}
    </div>
  );
};

export default ProgressInfo;
