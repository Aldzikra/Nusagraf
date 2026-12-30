import { Route, Routes } from "react-router";
import Workspaces from "../features/workspace/Workspaces";
import Sidebar from "./Sidebar";
import WorkspacePage from "./WorkspacePage";

export const App = () => (
  <div className="flex min-h-screen flex-col md:flex-row">
    <Sidebar />
    <main className="min-w-0 flex-1">
      <Routes>
        <Route path="/" element={<Workspaces />} />
        <Route
          path="/workspace/:id"
          element={<WorkspacePage key={location.pathname} />}
        />
      </Routes>
    </main>
  </div>
);
