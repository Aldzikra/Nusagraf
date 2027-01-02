import { Route, Routes } from "react-router";
import LandingPage from "../features/landing/LandingPage";
import Workspaces from "../features/workspace/Workspaces";
import Sidebar from "./Sidebar";
import WorkspacePage from "./WorkspacePage";

const AppShell = () => (
  <div className="flex min-h-screen flex-col md:flex-row">
    <Sidebar />
    <main className="min-w-0 flex-1">
      <Routes>
        <Route path="/workspaces" element={<Workspaces />} />
        <Route path="/workspace/:id/*" element={<WorkspacePage />} />
      </Routes>
    </main>
  </div>
);

export const App = () => (
  <Routes>
    <Route path="/" element={<LandingPage />} />
    <Route path="/*" element={<AppShell />} />
  </Routes>
);
