import { BarChart, Bar, XAxis, YAxis, Tooltip } from "recharts";

export default function ChartRenderer({ analytics }) {
  if (!analytics || !analytics.values) return null;

  const data = Object.entries(analytics.values).map(([k, v]) => ({
    name: k,
    value: v
  }));

  if (!data.length) return null;

  return (
    <BarChart width={420} height={240} data={data}>
      <XAxis dataKey="name" />
      <YAxis />
      <Tooltip />
      <Bar dataKey="value" />
    </BarChart>
  );
}