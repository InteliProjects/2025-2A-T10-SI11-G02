import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Checkbox } from "@/components/ui/checkbox";
import ViaHeader from "@/components/ViaHeader";
import Footer from "@/components/Footer";
import { Link } from "react-router-dom";

const CreateAccount = () => {
  const [formData, setFormData] = useState({
    nome: "",
    email: "",
    identidadeFuncional: "",
    acceptTerms: false
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    console.log("Criar conta:", formData);
  };

  return (
    <div className="min-h-screen bg-background flex flex-col">
      <ViaHeader />
      
      <main className="container mx-auto px-6 py-12 max-w-md flex-1">
        <div className="text-center mb-8">
          <h2 className="text-3xl font-bold text-foreground mb-2">Criar nova conta</h2>
          <p className="text-via-500">
            Já registrado?{" "}
            <Link to="/login" className="text-primary hover:underline">
              Login
            </Link>
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="space-y-2">
            <Label htmlFor="nome" className="text-sm font-medium text-foreground">
              NOME
            </Label>
            <Input
              id="nome"
              type="text"
              placeholder="Jiara Martins"
              value={formData.nome}
              onChange={(e) => setFormData(prev => ({ ...prev, nome: e.target.value }))}
              className="bg-input border-via-300 focus:border-primary"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="email" className="text-sm font-medium text-foreground">
              EMAIL
            </Label>
            <Input
              id="email"
              type="email"
              placeholder="hello@reallygreatsite.com"
              value={formData.email}
              onChange={(e) => setFormData(prev => ({ ...prev, email: e.target.value }))}
              className="bg-input border-via-300 focus:border-primary"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="identidade" className="text-sm font-medium text-foreground">
              IDENTIDADE FUNCIONAL
            </Label>
            <Input
              id="identidade"
              type="password"
              placeholder="••••••"
              value={formData.identidadeFuncional}
              onChange={(e) => setFormData(prev => ({ ...prev, identidadeFuncional: e.target.value }))}
              className="bg-input border-via-300 focus:border-primary"
            />
          </div>

          <Button 
            type="submit" 
            className="w-full bg-primary hover:bg-primary/90 text-primary-foreground font-medium py-3"
          >
            Criar conta
          </Button>

          <div className="flex items-start space-x-2">
            <Checkbox 
              id="terms"
              checked={formData.acceptTerms}
              onCheckedChange={(checked) => 
                setFormData(prev => ({ ...prev, acceptTerms: checked as boolean }))
              }
              className="mt-1"
            />
            <Label htmlFor="terms" className="text-sm text-via-500 leading-5">
              Este site utiliza cookies para melhorar sua experiência, personalizar conteúdo e analisar nosso tráfego. Ao continuar navegando, você concorda com o uso de cookies conforme nossa Política de Privacidade.
            </Label>
          </div>
        </form>
      </main>

      <Footer />
    </div>
  );
};

export default CreateAccount;