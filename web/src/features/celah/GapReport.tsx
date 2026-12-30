import { useQuery } from "@tanstack/react-query";
import { fetchGapReport } from "./api";
import type { ReactNode } from "react";

const angka = (n: number) => n.toLocaleString("id-ID");

const GapReport = ({
  workspaceId,
  topic,
  retry,
}: {
  workspaceId: string;
  topic: string;
  retry: ReactNode;
}) => {
  const {
    data: report,
    isPending,
    error,
  } = useQuery({
    queryKey: ["workspaces", workspaceId, ["celah"]],
    queryFn: () => fetchGapReport(workspaceId),
    retry: false,
  });

  if (isPending)
    return <p className="text-sm text-slate-500">Memuat laporan...</p>;
  if (error)
    return (
      <div className="space-y-4">
        <p className="text-sm text-slate-500">
          Laporan celah belum berhasil dihitung. Tanya dan Peta topik tetap bisa
          dipakai.
        </p>
        {retry}
      </div>
    );

  const topGaps = report.gaps.slice(0, 15);
  const isSparse = topGaps.every((gap) => gap.both < 5);

  return (
    <div className="space-y-8">
      <section className="space-y-3">
        <h2 className="text-lg font-bold">Celah yang layak dilirik</h2>
        <p className="text-sm text-slate-500">
          Ditulis AI dari jumlah paper di OpenAlex. Anggap sebagai dugaan awal,
          lalu periksa papernya
        </p>
        {report.insights.map((insight) => (
          <article
            key={insight.title}
            className="space-y-2 rounded-lg border border-slate-200 bg-white p-5"
          >
            <h3 className="font-semibold">{insight.title}</h3>
            <p className="text-sm text-slate-700">{insight.reason}</p>
            <p className="text-sm text-slate-700">
              <span className="font-semibold">Arah riset: </span>
              {insight.direction}
            </p>
            <p className="text-xs text-slate-500">
              {insight.topics.join(", ")}
            </p>
          </article>
        ))}
      </section>

      <section className="space-y-3">
        <h2 className="text-lg font-bold">Topik yang masih jarang digabung</h2>
        <p className="text-sm text-slate-500">
          Paper Indonesia dalam 3 tahun terakhir, diurutkan dari peluang
          terbesar
        </p>
        {isSparse && (
          <p className="rounded-md border border-amber-200 bg-amber-50 p-3 text-sm text-amber-900">
            Paper Indonesia tentang topik ini masih sedikit, jadi urutannya
            belum bisa diandalkan. Pakai daftar ini untuk mencari ide, bukan
            sebagai peringkat.
          </p>
        )}
        <table className="w-full rounded-lg border border-slate-200 bg-white text-sm">
          <thead>
            <tr className="border-b border-slate-200 text-left text-slate-500">
              <th className="p-3 font-medium">Topik</th>
              <th className="p-3 text-right font-medium">Semua paper</th>
              <th className="p-3 text-right font-medium">Bersama {topic}</th>
            </tr>
          </thead>
          <tbody>
            {topGaps.map((gap) => (
              <tr
                key={gap.name}
                className="border-b border-slate-100 last:border-0"
              >
                <td className="p-3 capitalize">{gap.name}</td>
                <td className="p-3 text-right tabular-nums">
                  {angka(gap.alone)}
                </td>
                <td className="p-3 text-right font-semibold tabular-nums text-primary">
                  {angka(gap.both)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  );
};

export default GapReport;
