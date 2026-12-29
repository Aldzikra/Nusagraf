import { NavLink, Route, Routes } from "react-router";
import Cari from "../features/cari/Cari";
import Celah from "../features/celah/Celah";
import PetaGraph from "../features/peta/PetaGraph";
import Tanya from "../features/tanya/Tanya";
import Workspaces from "../features/workspace/Workspaces";
import WorkspacePage from "./WorkspacePage";

const MENU = [
  { to: "/", label: "Cari" },
  { to: "/peta", label: "Peta" },
  { to: "/tanya", label: "Tanya" },
  { to: "/celah", label: "Celah" },
  { to: "/workspace", label: "Workspace" },
];

export const App = () => (
  <>
    <header className="border-b border-slate-200 bg-white">
      <nav className="mx-auto flex max-w-5xl items-center gap-6 px-6 py-4">
        <span className="text-lg font-bold text-primary">Nusagraf</span>
        {MENU.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            className={({ isActive }) =>
              isActive
                ? "text-sm font-semibold text-primary"
                : "text-sm text-slate-500 hover:text-slate-900"
            }
          >
            {item.label}
          </NavLink>
        ))}
      </nav>
    </header>

    <main>
      <Routes>
        <Route path="/" element={<Cari />} />
        <Route path="/peta" element={<PetaGraph />} />
        <Route path="/tanya" element={<Tanya />} />
        <Route path="/celah" element={<Celah />} />
        <Route path="/workspace" element={<Workspaces />} />
        <Route path="/workspace/:id" element={<WorkspacePage />} />
      </Routes>
    </main>
  </>
);
