import React, { createContext, useContext, useEffect, useState } from 'react';

export type ArtItem = { NR_ART: string; TITULO_PRINCIPAL?: string } & Record<string, any>;

type ItineraryContextValue = {
  arts: ArtItem[];
  add: (art: ArtItem) => void;
  remove: (nr_art: string) => void;
  contains: (nr_art: string) => boolean;
  clear: () => void;
  drawerOpen: boolean;
  openDrawer: () => void;
  closeDrawer: () => void;
  toggleDrawer: () => void;
};

const STORAGE_KEY = 'via_itinerary_v1';

const ItineraryContext = createContext<ItineraryContextValue | null>(null);

export const ItineraryProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [arts, setArts] = useState<ArtItem[]>(() => {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return [];
      return JSON.parse(raw) as ArtItem[];
    } catch {
      return [];
    }
  });

  const [drawerOpen, setDrawerOpen] = useState(false);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(arts));
    } catch {
      // ignore
    }
  }, [arts]);

  const add = (art: ArtItem) => {
    setArts(prev => {
      if (prev.some(a => String(a.NR_ART) === String(art.NR_ART))) return prev;
      return [...prev, art];
    });
  };

  const remove = (nr_art: string) => setArts(prev => prev.filter(a => String(a.NR_ART) !== String(nr_art)));

  const contains = (nr_art: string) => arts.some(a => String(a.NR_ART) === String(nr_art));

  const clear = () => setArts([]);

  const openDrawer = () => setDrawerOpen(true);
  const closeDrawer = () => setDrawerOpen(false);
  const toggleDrawer = () => setDrawerOpen(v => !v);

  return (
    <ItineraryContext.Provider value={{ arts, add, remove, contains, clear, drawerOpen, openDrawer, closeDrawer, toggleDrawer }}>
      {children}
    </ItineraryContext.Provider>
  );
};

export function useItinerary() {
  const ctx = useContext(ItineraryContext);
  if (!ctx) throw new Error('useItinerary must be used within ItineraryProvider');
  return ctx;
}

export default ItineraryContext;
