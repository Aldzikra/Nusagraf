import ReactMarkdown from "react-markdown";

const Markdown = ({ text }: { text: string }) => (
  <div className="prose prose-sm max-w-none">
    <ReactMarkdown>{text}</ReactMarkdown>
  </div>
);

export default Markdown;
