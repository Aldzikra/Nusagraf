import { useQuery } from "@tanstack/react-query";
import { Link, NavLink } from "react-router";
import { fetchWorkspaces } from "../features/workspace/api";

const Logo = () => (
  <svg width="24" height="24" viewBox="0 0 28 28" aria-hidden="true">
    <path d="M6 22V6L22 22V6" fill="none" stroke="#D81B27" strokeWidth="2" />
    <circle cx="6" cy="22" r="3.5" fill="#D81B27" />
    <circle cx="6" cy="6" r="3.5" fill="#D81B27" />
    <circle cx="22" cy="22" r="3.5" fill="#D81B27" />
    <circle cx="22" cy="6" r="3.5" fill="#D97706" />
  </svg>
);

const itemClass = ({ isActive }: { isActive: boolean }) =>
  `block shrink-0 truncate rounded-lg px-3 py-2.5 text-sm capitalize ${
    isActive
      ? "bg-primary-50 font-semibold text-primary"
      : "text-slate-600 hover:bg-slate-100"
  }`;

const Sidebar = () => {
  const { data: workspaces } = useQuery({
    queryKey: ["workspaces"],
    queryFn: fetchWorkspaces,
  });

  return (
    <aside className="flex shrink-0 flex-col gap-4 border-b border-slate-200 bg-white p-4 md:sticky md:top-0 md:h-screen md:w-64 md:border-r md:border-b-0">
      <Link
        to="/"
        className="flex items-center gap-2.5 px-3 text-lg font-bold tracking-tight"
      >
        <Logo />
        Nusagraf
      </Link>

      <NavLink to="/" end className={itemClass}>
        Workspace baru
      </NavLink>

      <nav
        aria-label="Daftar workspace"
        className="flex gap-1 overflow-auto md:flex-col"
      >
        {workspaces?.map((workspace) => (
          <NavLink
            key={workspace.id}
            to={`/workspace/${workspace.id}`}
            className={itemClass}
          >
            {workspace.topic}
          </NavLink>
        ))}
      </nav>
    </aside>
  );
};

export default Sidebar;
