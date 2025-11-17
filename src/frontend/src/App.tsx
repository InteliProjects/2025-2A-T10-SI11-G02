import { Toaster } from "@/components/ui/toaster";
import { Toaster as Sonner } from "@/components/ui/sonner";
import { TooltipProvider } from "@/components/ui/tooltip";
import { ItineraryProvider } from "./context/ItineraryContext";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import CreateAccount from "./pages/CreateAccount";
import Login from "./pages/Login";
import Itinerario from "./pages/Itinerario";
import CheckFraud from "./pages/CheckFraud";
import Results from "./pages/Results";
import ItineraryDrawer from "./components/ItineraryDrawer";

import ArtConsulta from "./pages/ArtConsulta";
import React from "react";
import { Navigate } from "react-router-dom";

function RequireAuth({ children }: { children: React.ReactNode }) {
  const user = React.useMemo(() => {
    try {
      return JSON.parse(localStorage.getItem("user") || "null");
    } catch {
      return null;
    }
  }, []);
  if (!user) {
    return <Navigate to="/login" replace />;
  }
  return <>{children}</>;
}

import NotFound from "./pages/NotFound";

const queryClient = new QueryClient();

const App = () => (
  <QueryClientProvider client={queryClient}>
    <TooltipProvider>
      <ItineraryProvider>
        <Toaster />
        <Sonner />
        <BrowserRouter>
          <ItineraryDrawer />
          <Routes>
          <Route path="/create-account" element={<CreateAccount />} />
          <Route path="/login" element={<Login />} />
          <Route path="/art-consulta" element={
            <RequireAuth>
              <ArtConsulta />
            </RequireAuth>
          } />

          <Route path="/" element={
            <RequireAuth>
              <ArtConsulta  />
            </RequireAuth>
          } />

          <Route path="/criar-itinerario" element={
            <RequireAuth>
              <Itinerario />
            </RequireAuth>
          } />
          <Route path="/check-fraud" element={
            <RequireAuth>
              <CheckFraud />
            </RequireAuth>
          } />
          
          <Route path="/results/:jobId" element={
            <RequireAuth>
              <Results />
            </RequireAuth>
          } />

          {/* ADD ALL CUSTOM ROUTES ABOVE THE CATCH-ALL "*" ROUTE */}
          <Route path="*" element={<NotFound />} />
          </Routes>
        </BrowserRouter>
      </ItineraryProvider>
    </TooltipProvider>
  </QueryClientProvider>
);

export default App;
