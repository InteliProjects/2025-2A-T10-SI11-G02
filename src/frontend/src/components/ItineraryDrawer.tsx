import React from "react";
import { useItinerary } from "@/context/ItineraryContext";
import { Button } from "@/components/ui/button";
import { Trash2, X } from "lucide-react";
import { useNavigate } from "react-router-dom";

export default function ItineraryDrawer() {
  const { arts: selectedArts, remove, drawerOpen, closeDrawer } = useItinerary();
  const navigate = useNavigate();

  return (
    <div className={`fixed top-0 right-0 h-full z-40 transition-transform duration-300 ${drawerOpen ? 'translate-x-0' : 'translate-x-full'} bg-white shadow-lg w-full max-w-xs flex flex-col`}>
      <div className="flex items-center justify-between px-4 py-3 border-b">
        <h2 className="font-bold text-lg">ARTs para Visitar</h2>
        <button onClick={() => closeDrawer()} className="p-1"><X className="w-5 h-5" /></button>
      </div>
      <div className="flex-1 overflow-y-auto px-4 py-2">
        {selectedArts.length === 0 ? (
          <p className="text-muted-foreground text-sm mt-4">Nenhuma ART adicionada.</p>
        ) : (
          <ul className="space-y-2">
            {selectedArts.map((art, i) => (
              <li key={art.NR_ART} className="flex items-center justify-between border-b pb-1">
                <div>
                  <span className="font-medium">{art.NR_ART}</span> <span className="text-xs text-muted-foreground">{art.TITULO_PRINCIPAL}</span>
                </div>
                <button onClick={() => remove(art.NR_ART)} className="p-1 text-destructive hover:bg-destructive/10 rounded"><Trash2 className="w-4 h-4" /></button>
              </li>
            ))}
          </ul>
        )}
      </div>
      <div className="p-4 border-t">
        <Button
          size="sm"
          className="w-full"
          disabled={selectedArts.length === 0}
          onClick={() => {
            // Close the drawer and navigate to the itinerary page while signaling
            // via location.state that the email modal should open automatically.
            closeDrawer();
            navigate('/criar-itinerario', { state: { openEmail: true } });
          }}
        >
          Iniciar roteiro
        </Button>
      </div>
    </div>
  );
}
