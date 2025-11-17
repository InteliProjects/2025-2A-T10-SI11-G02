import { useState, useMemo, useEffect } from "react";
import Spinner from "@/components/ui/Spinner";
import { getArts, getPredictionProbabilities, getArtById } from "../services/api";
import { getDistancePredictions } from "../services/distancePrediction";
import { interpretResponse } from "../helper/interpreter";
import { useToast } from "@/components/ui/use-toast";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Separator } from "@/components/ui/separator";
import { Badge } from "@/components/ui/badge";
import { Alert, AlertTitle, AlertDescription } from "@/components/ui/alert";
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from "@/components/ui/tooltip";
import { Search, Copy, CheckCircle2, Info, MapPin, FileText, UserCog, Home, Layers } from "lucide-react";
import ViaHeader from "@/components/ViaHeader";
import { useItinerary } from "../context/ItineraryContext";
import Footer from "@/components/Footer";

// Util: copia para a área de transferência
const useClipboard = () => {
  const [copied, setCopied] = useState(false);
  const copy = async (text: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      setTimeout(() => setCopied(false), 1200);
    } catch (e) {
      // silencioso
    }
  };
  return { copied, copy };
};

function ArtConsulta() {
  const [numeroArt, setNumeroArt] = useState("");
  const [loading, setLoading] = useState(false);
  const [output, setOutput] = useState("");
  const [loadingPrediction, setLoadingPrediction] = useState(false);
  const [artInfo, setArtInfo] = useState({
    creaEngenheiro: "",
    regiaoObra: "",
    enderecoObra: "",
    categoriaArt: "",
    observacao: "",
  });
  const [predictionProba, setPredictionProba] = useState<Array<{ label: string; score: number }>>([]);
  const [distancePrediction, setDistancePrediction] = useState<number | null>(null);
  const [finalResult, setFinalResult] = useState<number | null>(null);
  const { toast } = useToast();
  const isQueryReady = useMemo(() => (numeroArt?.trim()?.length ?? 0) >= 6, [numeroArt]);
  const { copied, copy } = useClipboard();

  const handleConsultar = async () => {
    setLoading(true);
    setOutput("");
    setPredictionProba([]);
    setDistancePrediction(null);
    setFinalResult(null);
    
    try {
      // Busca a ART diretamente pelo endpoint /arts/{id}
      const artData = await getArtById(numeroArt.trim());
      const art = artData?.art || artData;
      if (!art || !art.NR_ART) {
        setOutput("ART não encontrada.");
        setArtInfo({
          creaEngenheiro: "",
          regiaoObra: "",
          enderecoObra: "",
          categoriaArt: "",
          observacao: "",
        });
        toast({
          title: "ART não encontrada",
          description: "Nenhuma ART foi localizada com o número informado.",
          variant: "destructive"
        });
        setLoading(false);
        return;
      }

      setArtInfo((prev) => ({
        ...prev,
        creaEngenheiro: art.CREASP ? String(art.CREASP) : "",
        regiaoObra: art.UNIDADE_GRE_OBRA || "",
        enderecoObra: art.ENDERECO_OBRA || "",
        categoriaArt: art.TITULO_PRINCIPAL || "",
        observacao: art.OBSERVACAO_ART || "",
      }));

      setLoadingPrediction(true);
      
      // Buscar predições em paralelo
      const [predictionData, distanceData] = await Promise.all([
        getPredictionProbabilities(numeroArt.trim()),
        getDistancePredictions([numeroArt.trim()])
      ]);
      
      // Processar predição de probabilidades
      const probabilities = Array.isArray(predictionData?.probabilities) ? predictionData.probabilities : [];
      setPredictionProba(probabilities);
      
      // Processar predição de distância
      const distancePred = distanceData[numeroArt.trim()] || 0;
      setDistancePrediction(distancePred);
      
      // Calcular resultado final usando o interpreter
      if (probabilities.length > 0 && art.TITULO_PRINCIPAL) {
        const classes = probabilities.map(p => p.label);
        const scores = probabilities.map(p => p.score * 100); // converter para percentual
        const fraude_distancia = distancePred * 100; // converter para percentual
        
        const finalScore = interpretResponse(
          art.TITULO_PRINCIPAL,
          classes,
          scores,
          fraude_distancia
        );
        setFinalResult(finalScore);
      }
      
      setLoadingPrediction(false);
      setOutput("Consulta realizada com sucesso");
      toast({
        title: "Consulta realizada",
        description: "Os dados da ART e as predições foram carregados com sucesso.",
        variant: "default"
      });
    } catch (err) {
      setOutput("Erro ao consultar ART ou predições.");
      setArtInfo({
        creaEngenheiro: "",
        regiaoObra: "",
        enderecoObra: "",
        categoriaArt: "",
        observacao: "",
      });
      setPredictionProba([]);
      setDistancePrediction(null);
      setFinalResult(null);
      setLoadingPrediction(false);
      toast({
        title: "Erro na consulta",
        description: "Ocorreu um erro ao consultar a ART ou as predições.",
        variant: "destructive"
      });
    }
    setLoading(false);
  };
  return (
    <TooltipProvider>
      <div className="min-h-screen bg-gradient-to-b from-background to-muted/30 flex flex-col relative">
        {/* Spinner geral só aparece se estiver carregando e ainda não há dados da ART */}
        {loading && !artInfo.creaEngenheiro && !artInfo.regiaoObra && !artInfo.enderecoObra && (
          <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/30 backdrop-blur-sm">
            <Spinner size={56} />
          </div>
        )}
        <ViaHeader />

        <main className="container mx-auto px-4 md:px-6 lg:px-8 py-8 flex-1">
          <div className="grid grid-cols-1 lg:grid-cols-5 gap-6 lg:gap-8">
            {/* Coluna esquerda */}
            <div className="lg:col-span-2">
              <Card className="h-full">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2 text-2xl">
                    <Search className="h-6 w-6" /> Consultar ART
                  </CardTitle>
                  <CardDescription>
                    Informe o número da ART para consultar dados registrados.
                  </CardDescription>
                </CardHeader>
                <CardContent className="space-y-5">
                  <div className="space-y-2">
                    <Label htmlFor="numeroArt">Número da ART</Label>
                    <div className="flex gap-2 max-w-md">
                        <Input
                          id="numeroArt"
                          inputMode="numeric"
                          placeholder="Ex.: 000000"
                          value={numeroArt}
                          onChange={(e) => setNumeroArt(e.target.value)}
                          className="bg-input border-via-300 focus-visible:ring-1"
                          onKeyDown={(e) => {
                            if (e.key === "Enter" && isQueryReady && !loading) handleConsultar();
                          }}
                          disabled={loading}
                        />
                        <Button
                          onClick={handleConsultar}
                          disabled={!isQueryReady || loading}
                          className="px-6"
                        >
                          {loading ? <Spinner size={20} /> : "Consultar"}
                        </Button>
                    </div>
                    <p className="text-xs text-muted-foreground">Mínimo de 6 caracteres.</p>
                  </div>

                  <Separator />

                  <div className="space-y-2">
                    <Label htmlFor="observacao">Anotações (opcional)</Label>
                    <Textarea
                      id="observacao"
                      placeholder="Adicione observações para esta consulta..."
                      value={artInfo.observacao}
                      onChange={(e) => setArtInfo((prev) => ({ ...prev, observacao: e.target.value }))}
                      className="bg-input min-h-[140px] resize-y"
                    />
                  </div>

                  <div className="flex items-center gap-2">
                    <Button variant="secondary" onClick={() => {
                      setNumeroArt("");
                      setPredictionProba([]);
                      setDistancePrediction(null);
                      setFinalResult(null);
                    }} disabled={loading}>Limpar</Button>
                    <Button
                      variant="ghost"
                      onClick={() => {
                        setArtInfo({ creaEngenheiro: "", regiaoObra: "", enderecoObra: "", categoriaArt: "", observacao: "" });
                        setPredictionProba([]);
                        setDistancePrediction(null);
                        setFinalResult(null);
                      }}
                      disabled={loading}
                    >
                      Resetar formulário
                    </Button>
                  </div>
                </CardContent>
              </Card>
            </div>

            {/* Coluna direita */}
            <div className="lg:col-span-3">
              <Card className="h-full">
                <CardHeader className="flex flex-row items-start justify-between gap-4">
                  <div>
                    <CardTitle className="text-2xl">Informações da ART</CardTitle>
                    <CardDescription>Resumo estruturado dos dados consultados.</CardDescription>
                  </div>
                  <div className="flex items-center gap-2">
                    {artInfo.categoriaArt ? (
                      <Badge className="h-6" variant="secondary">
                        {artInfo.categoriaArt}
                      </Badge>
                    ) : null}
                    {/* Add to itinerary button */}
                    <AddToItineraryButton artNr={numeroArt.trim()} artTitle={artInfo.categoriaArt || ''} />
                  </div>
                </CardHeader>

                <CardContent>
                  {/* Empty state */}
                  {!artInfo.creaEngenheiro && !artInfo.regiaoObra && !artInfo.enderecoObra ? (
                    <div className="flex flex-col items-center justify-center py-16 text-center">
                      <FileText className="h-10 w-10 mb-3 text-muted-foreground" />
                      <p className="text-sm text-muted-foreground max-w-md">
                        Nenhuma informação disponível ainda. Realize uma consulta para visualizar os detalhes da ART.
                      </p>
                    </div>
                  ) : (
                    <div className="space-y-6">
                      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                        <Field label="CREA Engenheiro" icon={<UserCog className="h-4 w-4" />}> 
                          <div className="flex items-center gap-2">
                            <span className="font-medium tracking-tight">{artInfo.creaEngenheiro || "—"}</span>
                            {artInfo.creaEngenheiro ? (
                              <Tooltip>
                                <TooltipTrigger asChild>
                                  <Button
                                    variant="ghost"
                                    size="icon"
                                    className="h-7 w-7"
                                    onClick={() => copy(artInfo.creaEngenheiro)}
                                    aria-label="Copiar CREA"
                                  >
                                    {copied ? <CheckCircle2 className="h-4 w-4" /> : <Copy className="h-4 w-4" />}
                                  </Button>
                                </TooltipTrigger>
                                <TooltipContent>Copiar CREA</TooltipContent>
                              </Tooltip>
                            ) : null}
                          </div>
                        </Field>

                        <Field label="Região da obra" icon={<MapPin className="h-4 w-4" />}>
                          <span className="font-medium">{artInfo.regiaoObra || "—"}</span>
                        </Field>

                        <Field label="Endereço da obra" icon={<Home className="h-4 w-4" />}>
                          <span className="font-medium">{artInfo.enderecoObra || "—"}</span>
                        </Field>

                        <Field label="Categoria" icon={<Layers className="h-4 w-4" />}>
                          {artInfo.categoriaArt ? (
                            <Badge variant="outline">{artInfo.categoriaArt}</Badge>
                          ) : (
                            <span className="text-muted-foreground">—</span>
                          )}
                        </Field>
                      </div>

                      <Separator />

                      <div className="space-y-2">
                        <Label>Observação</Label>
                        <p className="text-sm leading-relaxed text-foreground/90 bg-muted/30 rounded-md p-3">
                          {artInfo.observacao || "Sem observações cadastradas."}
                        </p>
                      </div>
                      <div className="space-y-6">
                        {/* Resultado Final em Destaque */}
                        <div className="bg-muted/50 rounded-lg border-2 border-primary/20 p-4">
                          <Label className="flex items-center gap-2 text-foreground font-semibold">
                            🎯 Resultado Final 
                            <Tooltip>
                              <TooltipTrigger asChild>
                                <Info className="h-4 w-4 text-muted-foreground" />
                              </TooltipTrigger>
                              <TooltipContent>
                                <p>Resultado combinado das predições de título e distância</p>
                              </TooltipContent>
                            </Tooltip>
                          </Label>
                          <div className="mt-2">
                            {loadingPrediction ? (
                              <div className="flex items-center gap-3 py-2">
                                <div className="flex space-x-1">
                                  <div className="w-2 h-2 bg-primary rounded-full animate-pulse"></div>
                                  <div className="w-2 h-2 bg-primary/80 rounded-full animate-pulse" style={{animationDelay: '0.1s'}}></div>
                                  <div className="w-2 h-2 bg-primary/60 rounded-full animate-pulse" style={{animationDelay: '0.2s'}}></div>
                                  <div className="w-2 h-2 bg-primary/40 rounded-full animate-pulse" style={{animationDelay: '0.3s'}}></div>
                                  <div className="w-2 h-2 bg-primary/20 rounded-full animate-pulse" style={{animationDelay: '0.4s'}}></div>
                                </div>
                                <span className="text-muted-foreground animate-pulse">
                                  🧠 Analisando padrões...
                                </span>
                              </div>
                            ) : finalResult !== null ? (
                              <div className="flex items-center justify-between">
                                <span className="font-bold text-xl text-foreground">
                                  Probabilidade de fraude: {finalResult.toFixed(1)}%
                                </span>
                                <Badge 
                                  variant={finalResult > 70 ? "destructive" : finalResult > 40 ? "secondary" : "default"}
                                  className="text-sm px-3 py-1"
                                >
                                  {finalResult > 70 ? "🔴 Alto Risco" : finalResult > 40 ? "🟡 Médio Risco" : "🟢 Baixo Risco"}
                                </Badge>
                              </div>
                            ) : (
                              <span className="text-muted-foreground">Aguardando predições...</span>
                            )}
                          </div>
                        </div>

                        {/* Predições Individuais em Grid */}
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                          <Card className="border-muted-foreground/20">
                            <CardHeader className="pb-3">
                              <CardTitle className="text-sm flex items-center gap-2 text-foreground">
                                📊 Predição por Título
                              </CardTitle>
                            </CardHeader>
                            <CardContent>
                              {loadingPrediction ? (
                                <div className="flex flex-col items-center justify-center py-4 space-y-2">
                                  <div className="relative">
                                    <div className="w-8 h-8 border-2 border-primary/30 rounded-full"></div>
                                    <div className="w-8 h-8 border-2 border-primary border-t-transparent rounded-full animate-spin absolute top-0 left-0"></div>
                                  </div>
                                  <span className="text-xs text-muted-foreground animate-pulse">
                                    🔍 Processando conteúdo...
                                  </span>
                                </div>
                              ) : predictionProba.length > 0 ? (
                                <div className="space-y-2">
                                  {predictionProba.slice(0, 3).map((p, i) => (
                                    <div key={i} className="flex items-center justify-between text-sm">
                                      <span className="font-medium text-foreground truncate pr-2">
                                        {p.label}
                                      </span>
                                      <Badge variant="outline" className="text-xs">
                                        {(p.score * 100).toFixed(1)}%
                                      </Badge>
                                    </div>
                                  ))}
                                  {predictionProba.length > 3 && (
                                    <p className="text-xs text-muted-foreground">
                                      +{predictionProba.length - 3} outras classificações
                                    </p>
                                  )}
                                </div>
                              ) : (
                                <span className="text-sm text-muted-foreground">Sem predição disponível</span>
                              )}
                            </CardContent>
                          </Card>

                          <Card className="border-muted-foreground/20">
                            <CardHeader className="pb-3">
                              <CardTitle className="text-sm flex items-center gap-2 text-foreground">
                                🗺️ Predição por Distância
                              </CardTitle>
                            </CardHeader>
                            <CardContent>
                              {loadingPrediction ? (
                                <div className="flex flex-col items-center justify-center py-4 space-y-2">
                                  <div className="flex space-x-1">
                                    <div className="w-1 h-6 bg-primary rounded animate-bounce"></div>
                                    <div className="w-1 h-6 bg-primary/80 rounded animate-bounce" style={{animationDelay: '0.1s'}}></div>
                                    <div className="w-1 h-6 bg-primary/60 rounded animate-bounce" style={{animationDelay: '0.2s'}}></div>
                                    <div className="w-1 h-6 bg-primary/40 rounded animate-bounce" style={{animationDelay: '0.3s'}}></div>
                                    <div className="w-1 h-6 bg-primary/60 rounded animate-bounce" style={{animationDelay: '0.4s'}}></div>
                                    <div className="w-1 h-6 bg-primary/80 rounded animate-bounce" style={{animationDelay: '0.5s'}}></div>
                                    <div className="w-1 h-6 bg-primary rounded animate-bounce" style={{animationDelay: '0.6s'}}></div>
                                  </div>
                                  <span className="text-xs text-muted-foreground animate-pulse">
                                    📍 Calculando proximidade...
                                  </span>
                                </div>
                              ) : distancePrediction !== null ? (
                                <div className="space-y-2">
                                  <div className="flex items-center justify-between">
                                    <span className="text-sm font-medium text-foreground">
                                      Probabilidade de fraude
                                    </span>
                                    <Badge 
                                      variant={distancePrediction > 0.7 ? "destructive" : distancePrediction > 0.4 ? "secondary" : "default"}
                                      className="text-xs"
                                    >
                                      {(distancePrediction * 100).toFixed(1)}%
                                    </Badge>
                                  </div>
                                  <div className="w-full bg-muted rounded-full h-2">
                                    <div 
                                      className={`h-2 rounded-full transition-all duration-300 ${
                                        distancePrediction > 0.7 ? 'bg-destructive' : 
                                        distancePrediction > 0.4 ? 'bg-secondary-foreground' : 'bg-primary'
                                      }`}
                                      style={{ width: `${Math.min(distancePrediction * 100, 100)}%` }}
                                    ></div>
                                  </div>
                                </div>
                              ) : (
                                <span className="text-sm text-muted-foreground">Sem predição disponível</span>
                              )}
                            </CardContent>
                          </Card>
                        </div>
                      </div>
                    </div>
                  )}
                </CardContent>
              </Card>
            </div>
          </div>
        </main>

        <Footer />
      </div>
    </TooltipProvider>
  );
}

function Field({ label, icon, children }: { label: string; icon?: React.ReactNode; children: React.ReactNode }) {
  return (
    <div className="space-y-1.5">
      <div className="flex items-center gap-2 text-sm text-muted-foreground">
        {icon}
        <span>{label}</span>
      </div>
      <div>{children}</div>
    </div>
  );
}

function AddToItineraryButton({ artNr, artTitle }: { artNr: string; artTitle?: string }) {
  const { add, contains } = useItinerary();
  const already = artNr ? contains(artNr) : false;
  return (
    <Button
      size="sm"
      variant={already ? 'secondary' : 'outline'}
      onClick={() => {
        if (!artNr) return;
        add({ NR_ART: artNr, TITULO_PRINCIPAL: artTitle || '' });
      }}
      disabled={!artNr}
    >
      {already ? 'Adicionado' : 'Adicionar ao Itinerário'}
    </Button>
  );
}

export default ArtConsulta;