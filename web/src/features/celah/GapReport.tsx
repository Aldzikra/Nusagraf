import { useQuery } from "@tanstack/react-query";
import { fetchGapReport } from "./api";

const angka = (n: number) => n.toLocaleString("id-ID");

const GapReport = ({
  workspaceId,
  topic,
}: {
  workspaceId: string;
  topic: string;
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
      <p className="text-sm text-slate-500">Laporan celah belum tersedia</p>
    );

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
        <table className="w-full rounded-lg border border-slate-200 bg-white text-sm">
          <thead>
            <tr className="border-b border-slate-200 text-left text-slate-500">
              <th className="p-3 font-medium">Topik</th>
              <th className="p-3 text-right font-medium">Semua paper</th>
              <th className="p-3 text-right font-medium">Bersama {topic}</th>
            </tr>
          </thead>
          <tbody>
            {report.gaps.slice(0, 15).map((gap) => (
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
