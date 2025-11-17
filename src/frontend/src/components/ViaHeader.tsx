import { Link, useLocation } from "react-router-dom";
import { UserCircle2, Route, FileText, Search } from "lucide-react";
import { useItinerary } from "../context/ItineraryContext";
import React from "react";

function getUser() {
  try {
    return JSON.parse(localStorage.getItem("user") || "null");
  } catch {
    return null;
  }
}

const ViaHeader = () => {
  const [user, setUser] = React.useState(getUser());
  const location = useLocation();

  React.useEffect(() => {
    const onStorage = () => setUser(getUser());
    window.addEventListener("storage", onStorage);
    return () => window.removeEventListener("storage", onStorage);
  }, []);

  React.useEffect(() => {
    setUser(getUser());
  }, [location]);

  // Helper to check if a path is active
  const isActive = (path: string) => location.pathname === path;
  const itinerary = useItinerary();

  return (
    <header className="bg-card border-b border-via-200 px-4 md:px-8 py-2 shadow-sm sticky top-0 z-20">
      <div className="flex items-center justify-between gap-4">
        <Link to="/" className="flex items-center gap-2 select-none">
          <span className="bg-gradient-to-r from-primary to-via-500 rounded-full p-2">
            <Route className="h-6 w-6 text-white" />
          </span>
          <span className="text-xl font-extrabold tracking-tight text-foreground">VIA</span>
        </Link>
        <nav className="flex items-center gap-2 md:gap-4">
          {user && (
            <>
              <Link
                to="/art-consulta"
                className={`text-via-600 hover:text-primary font-medium px-2 py-1 rounded transition-colors flex items-center gap-1 ${
                  isActive("/art-consulta") ? "border-b-2 border-primary" : ""
                }`}
              >
                <Search className="h-4 w-4" /> Consulta
              </Link>
              <Link
                to="/check-fraud"
                className={`text-via-600 hover:text-primary font-medium px-2 py-1 rounded transition-colors flex items-center gap-1 ${
                  isActive("/check-fraud") ? "border-b-2 border-primary" : ""
                }`}
              >
                <FileText className="h-4 w-4" /> Análise
              </Link>
              <Link
                to="/criar-itinerario"
                className={`text-via-600 hover:text-primary font-medium px-2 py-1 rounded transition-colors flex items-center gap-1 ${
                  isActive("/criar-itinerario") ? "border-b-2 border-primary" : ""
                }`}
              >
                <Route className="h-4 w-4" /> Criar Itinerário
              </Link>
              <button
                onClick={() => itinerary.openDrawer()}
                title="Ver Itinerário"
                className="ml-2 px-2 py-1 text-sm rounded bg-primary text-white flex items-center gap-2"
              >
                Itinerário
                <span className="bg-white text-primary px-2 py-0.5 rounded text-xs font-semibold">{itinerary.arts.length}</span>
              </button>
            </>
          )}
        </nav>
        <div className="flex items-center gap-2">
          {user ? (
            <>
              <span className="flex items-center gap-1 text-sm text-foreground bg-via-100 px-2 py-1 rounded">
                <UserCircle2 className="h-5 w-5 text-via-500" />
                {user.username}
              </span>
              <button
                className="ml-2 px-2 py-1 text-xs rounded bg-via-200 hover:bg-via-300 text-via-700 font-semibold transition-colors"
                onClick={() => {
                  localStorage.removeItem("user");
                  window.location.href = "/login";
                }}
                title="Sair"
              >
                Logout
              </button>
            </>
          ) : null}
        </div>
      </div>
    </header>
  );
};

export default ViaHeader;