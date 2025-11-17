import React, { useEffect, useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import ViaHeader from "@/components/ViaHeader";
import { useItinerary } from "../context/ItineraryContext";
import { Button } from "@/components/ui/button";
import { getArts } from "../services/api";
import { getDistancePredictions } from "../services/distancePrediction";
import { getBatchPredictionProbabilities } from "../services/batchPredictionProba";
import Spinner from "@/components/ui/Spinner";
import { Plus, Trash2, X, AlertTriangle, CheckCircle, XCircle } from "lucide-react";
import EmailModal from "@/components/EmailModal";
import { sendRoteiro } from "@/services/api";
import { interpretResponse } from "../helper/interpreter";


const IMPORTANT_FIELDS = [
  { key: "NR_ART", label: "Nº ART" },
  { key: "CREASP", label: "CREA" },
  { key: "TITULO_PRINCIPAL", label: "Título" },
  { key: "CIDADE_OBRA", label: "Cidade Obra" },
  { key: "STATUS_ART", label: "Status" },
];

const TABS = [
  { id: 'profissional', label: 'Profissional' },
  { id: 'empresa', label: 'Empresa' },
  { id: 'obra', label: 'Obra/Serviço' },
  { id: 'art', label: 'Detalhes ART' },
];

const PAGE_SIZE = 10;

// Função para obter o nível de risco baseado na probabilidade final
const getRiskLevel = (probability: number) => {
  if (probability >= 80) return { 
    level: 'Alto', 
    color: 'text-red-700 bg-red-100',
    icon: XCircle,
    iconColor: 'text-red-500'
  };
  if (probability >= 50) return { 
    level: 'Médio', 
    color: 'text-yellow-700 bg-yellow-100',
    icon: AlertTriangle,
    iconColor: 'text-yellow-500'
  };
  return { 
    level: 'Baixo', 
    color: 'text-green-700 bg-green-100',
    icon: CheckCircle,
    iconColor: 'text-green-500'
  };
};

export default function Itinerario() {

  const [arts, setArts] = useState<any[]>([]);
  const [search, setSearch] = useState("");
  const [expanded, setExpanded] = useState<number | null>(null);
  const [activeTab, setActiveTab] = useState<'profissional' | 'empresa' | 'obra' | 'art'>('profissional');
  const [page, setPage] = useState(1);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(false);
  const { arts: selectedArts, add: addToItinerary, remove: removeFromItinerary, contains: itineraryContains, drawerOpen, openDrawer, closeDrawer } = useItinerary();
  const [openEmailModal, setOpenEmailModal] = useState(false);
  const [email, setEmail] = useState("");
  const [sendingEmail, setSendingEmail] = useState(false);
  const [emailSendResult, setEmailSendResult] = useState<string | null>(null);
  const [distancePredictions, setDistancePredictions] = useState<Record<string, number>>({});
  const [probaPredictions, setProbaPredictions] = useState<Record<string, { label: string, score: number }[]>>({});
  const location = useLocation();
  const navigate = useNavigate();

  useEffect(() => {
    setLoading(true);
    getArts(page, PAGE_SIZE)
      .then(async res => {
        const artsList = (res.arts || []).map((art: any) => ({ ...art, NR_ART: String(art.NR_ART) }));
        setArts(artsList);
        setTotal(res.total || 0);
        // Buscar predições de distância para todos os NR_ARTs da página
        if (artsList.length > 0) {
          const nrArts = artsList.map(a => a.NR_ART);
          try {
            const [distance, proba] = await Promise.all([
              getDistancePredictions(nrArts),
              getBatchPredictionProbabilities(nrArts)
            ]);
            setDistancePredictions(distance);
            setProbaPredictions(proba);
          } catch {
            setDistancePredictions({});
            setProbaPredictions({});
          }
        } else {
          setDistancePredictions({});
          setProbaPredictions({});
        }
      })
      .finally(() => setLoading(false));
  }, [page]);

  // Open the email modal if navigation state asked for it.
  useEffect(() => {
    try {
      const s: any = (location && (location as any).state) || {};
      if (s.openEmail) {
        setOpenEmailModal(true);
        // clear the state so it doesn't re-open on refresh/back
        navigate(location.pathname, { replace: true, state: {} });
      }
    } catch (e) {
      // ignore
    }
  }, [location, navigate]);

  // drawerOpen is controlled globally in context

  const filtered = arts.filter((art: any) =>
    art.NR_ART.includes(search) ||
    String(art.CREASP).includes(search) ||
    (art.CIDADE_OBRA || "").toLowerCase().includes(search.toLowerCase())
  );

  const totalPages = Math.ceil((total || (page * PAGE_SIZE + (arts.length < PAGE_SIZE ? 0 : 1))) / PAGE_SIZE);

  return (
    <div className="min-h-screen bg-background flex flex-col">
      {/* Global ItineraryDrawer is rendered in App so it's available on every page */}
      {/* Spinner geral só aparece se estiver carregando e ainda não há dados da ART */}
      {loading && !arts.length && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/30 backdrop-blur-sm">
          <Spinner size={56} />
        </div>
      )}
      <ViaHeader />
      <main className="container mx-auto px-4 py-6 flex-1">
        <div className="flex items-center justify-between mb-4">
          <h1 className="text-2xl font-bold text-foreground">Itinerário de ARTs</h1>
          <Button size="sm" variant="secondary" onClick={() => openDrawer()}>
            Ver lista ({selectedArts.length})
          </Button>
        </div>
        <div className="mb-4 flex flex-col sm:flex-row gap-2 items-center">
          <input
            type="text"
            placeholder="Pesquisar por Nº ART, CREA ou Cidade"
            value={search}
            onChange={e => setSearch(e.target.value)}
            className="border rounded px-3 py-2 w-full sm:w-80"
          />
        </div>
        <div className="overflow-x-auto">
          <table className="min-w-full bg-white rounded shadow text-sm">
            <thead>
              <tr>
                {IMPORTANT_FIELDS.map(f => (
                  <th key={f.key} rowSpan={2} className="px-3 py-2 border-b font-semibold text-left bg-via-100 align-middle">{f.label}</th>
                ))}
                <th className="px-3 py-2 border-b font-semibold text-center bg-via-100">Engenheiro ideal</th>
                <th className="px-3 py-2 border-b font-semibold text-center bg-via-100">Probabilidade</th>
                <th className="px-3 py-2 border-b font-semibold text-center bg-via-100">Risco Fraude</th>
                <th rowSpan={2} className="px-3 py-2 border-b bg-via-100"></th>
                <th rowSpan={2} className="px-3 py-2 border-b bg-via-100 text-right">Adicionar</th>
              </tr>
              <tr>
                <th className="px-3 py-2 border-b font-semibold text-left bg-via-100"></th>
                <th className="px-3 py-2 border-b font-semibold text-left bg-via-100"></th>
                <th className="px-3 py-2 border-b font-semibold text-left bg-via-100"></th>
              </tr>
            </thead>
            <tbody>
              {filtered.map((art: any, idx: number) => (
                <React.Fragment key={art.NR_ART}>
                  <tr className="hover:bg-via-50 transition">
                    {IMPORTANT_FIELDS.map(f => (
                      <td key={f.key} className="px-3 py-2 border-b">{art[f.key] ?? "—"}</td>
                    ))}
                    {/* Engenheiro ideal */}
                    <td className="px-3 py-2 border-b align-middle">
                      {loading || distancePredictions[art.NR_ART] === undefined || !probaPredictions[art.NR_ART] ? (
                        <div className="flex items-center justify-center h-10">
                          <Spinner size={20} />
                        </div>
                      ) : (
                        <span
                          className="inline-block rounded-full px-2 py-0.5 text-xs font-bold uppercase tracking-wide shadow-sm text-blue-800"
                          style={{
                            background: probaPredictions[art.NR_ART][0]?.score !== undefined
                              ? `rgba(${Math.round(255 * (1 - probaPredictions[art.NR_ART][0].score))},${Math.round(180 * probaPredictions[art.NR_ART][0].score)},0,0.18)`
                              : '#e0e0e0',
                          }}
                        >
                          {probaPredictions[art.NR_ART][0]?.label || "—"}
                        </span>
                      )}
                    </td>
                    {/* Probabilidade */}
                    <td className="px-3 py-2 border-b align-middle">
                      {loading || distancePredictions[art.NR_ART] === undefined || !probaPredictions[art.NR_ART] ? (
                        <div className="flex items-center justify-center h-10">
                          <Spinner size={20} />
                        </div>
                      ) : (
                        <span className="text-xs font-mono text-gray-600 bg-gray-100 rounded px-1">
                          {probaPredictions[art.NR_ART][0]?.score !== undefined ? (probaPredictions[art.NR_ART][0].score * 100).toFixed(1) + "%" : "—"}
                        </span>
                      )}
                    </td>
                    {/* Risco Fraude */}
                    <td className="px-3 py-2 border-b align-middle">
                      {loading || distancePredictions[art.NR_ART] === undefined || !probaPredictions[art.NR_ART] ? (
                        <div className="flex items-center justify-center h-10">
                          <Spinner size={20} />
                        </div>
                      ) : (() => {
                        // Calcula a probabilidade final usando interpretResponse
                        const classesPreditas = probaPredictions[art.NR_ART].map(p => p.label);
                        const probabilidades = probaPredictions[art.NR_ART].map(p => p.score * 100);
                        const fraudeDistancia = distancePredictions[art.NR_ART] * 100;
                        const tituloOriginal = art.TITULO_PRINCIPAL || "";
                        
                        const riscoFinal = interpretResponse(
                          tituloOriginal,
                          classesPreditas,
                          probabilidades,
                          fraudeDistancia
                        );
                        
                        const risk = getRiskLevel(riscoFinal);
                        const Icon = risk.icon;
                        
                        return (
                          <div className="flex items-center gap-2">
                            <Icon className={`h-4 w-4 ${risk.iconColor}`} />
                            <span className={`text-xs font-semibold px-2 py-1 rounded-full ${risk.color}`}>
                              {risk.level}
                            </span>
                            <span className="text-xs font-mono text-gray-600">
                              {Math.round(riscoFinal)}%
                            </span>
                          </div>
                        );
                      })()}
                    </td>
                    <td className="px-3 py-2 border-b">
                      <Button size="sm" variant="outline" onClick={() => setExpanded(expanded === idx ? null : idx)}>
                        {expanded === idx ? (
                            <span className="inline-block text-via-700" style={{ fontSize: 18, lineHeight: 1 }}>
                                <svg width="18" height="18" viewBox="0 0 20 20" fill="none">
                                    <path d="M5 12l5-5 5 5" stroke="#000000ff" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"/>
                                </svg>
                            </span>
                        ) : (
                            <span className="inline-block text-via-700" style={{ fontSize: 18, lineHeight: 1 }}>
                                <svg width="18" height="18" viewBox="0 0 20 20" fill="none">
                                    <path d="M5 8l5 5 5-5" stroke="#000000ff" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"/>
                                </svg>
                            </span>
                        )}
                      </Button>
                    </td>
                    <td className="px-3 py-2 border-b text-right">
                      <Button
                        size="icon"
                        variant={itineraryContains(art.NR_ART) ? "secondary" : "outline"}
                        onClick={() => {
                          if (!itineraryContains(art.NR_ART)) addToItinerary({ ...art, NR_ART: String(art.NR_ART) });
                          openDrawer();
                        }}
                        disabled={itineraryContains(art.NR_ART)}
                        aria-label="Adicionar à lista"
                      >
                        <Plus className="w-4 h-4" />
                      </Button>
                    </td>
                  </tr>
                  {expanded === idx && (
                    <tr>
                      <td colSpan={IMPORTANT_FIELDS.length + 3} className="bg-via-50 px-6 py-5">
                        <div className="pt-1">
                          <div className="grid grid-cols-1 md:grid-cols-[320px_1fr] gap-4">
                            <div>
                              <div className="flex items-center justify-between mb-3">
                                <div className="text-sm font-semibold text-via-700">Risco por distância</div>
                                <div className="flex items-center gap-2">
                                  {distancePredictions[art.NR_ART] === undefined ? (
                                    <span className="text-xs text-gray-500">--</span>
                                  ) : (
                                    <div className="flex items-center gap-2">
                                      <div className="flex items-center gap-2 px-2 py-1 rounded-md border bg-white">
                                        <span className="w-3 h-3 rounded-full" style={{ background: getFraudeColor(distancePredictions[art.NR_ART]) }} />
                                        <span className="text-xs font-mono text-gray-800">{(distancePredictions[art.NR_ART]*100).toFixed(1)}%</span>
                                      </div>
                                      <span className="text-xs text-muted-foreground">Risco (distância)</span>
                                    </div>
                                  )}
                                </div>
                              </div>

                              <div className="space-y-3">
                                {[0,1,2].map(i => {
                                  const pred = probaPredictions[art.NR_ART]?.[i];
                                  const score = pred?.score ?? 0;
                                  const label = pred?.label || '—';
                                  return (
                                    <div key={i} className="flex items-center gap-3 p-3 rounded-lg border bg-white shadow-sm">
                                      <div className={`w-12 h-12 rounded-full flex items-center justify-center text-white font-bold ${i===0 ? 'bg-green-600' : i===1 ? 'bg-yellow-600' : 'bg-red-600'}`}>{i+1}</div>
                                      <div className="flex-1 min-w-0">
                                        <div className="text-sm font-semibold truncate" title={label}>{label}</div>
                                        <div className="text-xs font-mono text-gray-600">{pred?.score !== undefined ? (pred.score*100).toFixed(1)+'%' : '—'}</div>
                                      </div>
                                      <div className="w-24">
                                        <div className="h-2 bg-gray-100 rounded overflow-hidden">
                                          <div className="h-full bg-gradient-to-r from-via-600 to-via-400" style={{ width: `${Math.min(100,Math.round(score*100))}%` }} />
                                        </div>
                                      </div>
                                    </div>
                                  );
                                })}
                              </div>
                            </div>

                            <div>
                              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
                                <div>
                                  <div className="font-semibold text-via-700 mb-1 text-sm">Profissional</div>
                                  <div className="text-xs text-gray-700 space-y-1">
                                    <div><span className="font-semibold">Unidade GRE:</span> {art.UNIDADE_GRE_PROF || '—'}</div>
                                    <div><span className="font-semibold">Endereço:</span> {art.ENDERECO_PROF || '—'}</div>
                                    <div><span className="font-semibold">Bairro:</span> {art.BAIRRO_PROF || '—'}</div>
                                    <div><span className="font-semibold">CEP:</span> {art.CEP_PROF || '—'}</div>
                                    <div><span className="font-semibold">Cidade:</span> {art.CIDADE_PROF || '—'}</div>
                                    <div><span className="font-semibold">UF:</span> {art.UF_PROF || '—'}</div>
                                    <div><span className="font-semibold">NR_EMP:</span> {art.NR_EMP || '—'}</div>
                                  </div>
                                  <div className="font-semibold text-via-700 mt-4 mb-1 text-sm">Empresa</div>
                                  <div className="text-xs text-gray-700 space-y-1">
                                    <div><span className="font-semibold">Unidade GRE:</span> {art.UNIDADE_GRE_EMP || '—'}</div>
                                    <div><span className="font-semibold">Endereço:</span> {art.ENDERECO_EMP || '—'}</div>
                                    <div><span className="font-semibold">Bairro:</span> {art.BAIRRO_EMP || '—'}</div>
                                    <div><span className="font-semibold">CEP:</span> {art.CEP_EMP || '—'}</div>
                                    <div><span className="font-semibold">Cidade:</span> {art.CIDADE_EMP || '—'}</div>
                                    <div><span className="font-semibold">UF:</span> {art.UF_EMP || '—'}</div>
                                  </div>
                                </div>
                                <div>
                                  <div className="font-semibold text-via-700 mb-1 text-sm">Obra</div>
                                  <div className="text-xs text-gray-700 space-y-1">
                                    <div><span className="font-semibold">Unidade GRE:</span> {art.UNIDADE_GRE_OBRA || '—'}</div>
                                    <div><span className="font-semibold">Endereço:</span> {art.ENDERECO_OBRA || '—'}</div>
                                    <div><span className="font-semibold">Bairro:</span> {art.BAIRRO_OBRA || '—'}</div>
                                    <div><span className="font-semibold">CEP:</span> {art.CEP_OBRA || '—'}</div>
                                    <div><span className="font-semibold">Cidade:</span> {art.CIDADE_OBRA || '—'}</div>
                                    <div><span className="font-semibold">UF:</span> {art.UF_OBRA || '—'}</div>
                                  </div>
                                  <div className="font-semibold text-via-700 mt-4 mb-1 text-sm">ART</div>
                                  <div className="text-xs text-gray-700 space-y-1">
                                    <div><span className="font-semibold">Tipo:</span> {art.TIPO_ART || '—'}</div>
                                    <div><span className="font-semibold">Atividades:</span> {art.ATIVIDADES || '—'}</div>
                                    <div><span className="font-semibold">Obra/Serviço:</span> {art.OBRA_SERV || '—'}</div>
                                    <div><span className="font-semibold">Contratante:</span> {art.CONTRATANTE || '—'}</div>
                                    <div><span className="font-semibold">Valor Pago:</span> {art.VL_PAGO || '—'}</div>
                                    <div><span className="font-semibold">Data Pgto:</span> {art.DT_PGTO || '—'}</div>
                                    <div><span className="font-semibold">Data Baixa:</span> {art.DT_BAIXA || '—'}</div>
                                    <div><span className="font-semibold">Motivo Baixa:</span> {art.MOTIVO_BAIXA || '—'}</div>
                                    <div><span className="font-semibold">Data Registro (old):</span> {art.DT_REGISTRO_ART_old || '—'}</div>
                                    <div><span className="font-semibold">Data Registro:</span> {art.DT_REGISTRO_ART || '—'}</div>
                                    <div><span className="font-semibold">Ano:</span> {art.ano || '—'}</div>
                                    <div><span className="font-semibold">Data Status:</span> {art.DT_STATUS_ART || '—'}</div>
                                  </div>
                                </div>
                              </div>

                              {art.OBSERVACAO_ART && (
                                <div className="mt-4 p-3 rounded bg-via-100 text-xs text-gray-800 border border-via-200">
                                  <span className="font-semibold text-via-700">Observação: </span>{art.OBSERVACAO_ART}
                                </div>
                              )}
                            </div>
                          </div>
                        </div>
                      </td>
                    </tr>
                  )}
                </React.Fragment>
              ))}
              {filtered.length === 0 && (
                <tr>
                  <td colSpan={IMPORTANT_FIELDS.length + 2} className="text-center text-muted-foreground py-8">
                    Nenhuma ART encontrada.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
        <div className="flex justify-center items-center gap-2 mt-4">
          <Button size="sm" variant="outline" disabled={page === 1} onClick={() => setPage(page - 1)}>
            Anterior
          </Button>
          <span className="text-sm">Página {page} de {totalPages}</span>
          <Button size="sm" variant="outline" disabled={arts.length < PAGE_SIZE} onClick={() => setPage(page + 1)}>
            Próxima
          </Button>
        </div>
    <EmailModal
      open={openEmailModal}
      email={email}
      onEmailChange={(e) => { setEmail(e); setEmailSendResult(null); }}
      onSend={async () => {
        setSendingEmail(true);
        try {
          await sendRoteiro(selectedArts.map(a => String(a.NR_ART)), email);
          setEmailSendResult('Roteiro enviado com sucesso!');
        } catch {
          setEmailSendResult('Erro ao enviar o roteiro. Tente novamente.');
        }
        setSendingEmail(false);
      }}
      onCancel={() => {
        setOpenEmailModal(false);
        setEmail("");
        setEmailSendResult(null);
        setSendingEmail(false);
      }}
      sending={sendingEmail}
      sendResult={emailSendResult}
    />

      </main>
    </div>
  );
}

// Função utilitária para cor do indicador
function getFraudeColor(val: number) {
  if (val >= 0.7) return '#d90429'; // vermelho
  if (val >= 0.4) return '#ff8800'; // laranja
  return '#008000'; // verde
}
