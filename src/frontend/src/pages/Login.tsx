import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Checkbox } from "@/components/ui/checkbox";
import ViaHeader from "@/components/ViaHeader";
import Footer from "@/components/Footer";
import { Link } from "react-router-dom";

const Login = () => {
  const [formData, setFormData] = useState({
    email: "",
    identidadeFuncional: "",
    acceptTerms: false
  });

  const [error, setError] = useState("");

  // Usuários de teste
  const USERS = [
    { username: "admin", password: "admin123", role: "Administrador" },
    { username: "engenheiro", password: "eng123", role: "Engenheiro" },
  ];

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    // Autenticação mockada
    const found = USERS.find(
      (u) => u.username === formData.email && u.password === formData.identidadeFuncional
    );
    if (found) {
      localStorage.setItem("user", JSON.stringify(found));
      setError("");
      window.location.href = "/art-consulta";
    } else {
      setError("Usuário ou senha inválidos.");
    }
  };

  return (
    <div className="min-h-screen bg-background flex flex-col">
      <ViaHeader />
      
      <main className="container mx-auto px-6 py-12 max-w-md flex-1">
        <div className="text-center mb-8">
          <h2 className="text-3xl font-bold text-foreground mb-2">Login</h2>
          <p className="text-via-500">
            Logue para continuar
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          {error && <div className="text-red-500 text-sm text-center">{error}</div>}
          <div className="space-y-2">
            <Label htmlFor="email" className="text-sm font-medium text-foreground">
              Usuário
            </Label>
            <Input
              id="email"
              type="text"
              placeholder="usuario"
              value={formData.email}
              onChange={(e) => setFormData(prev => ({ ...prev, email: e.target.value }))}
              className="bg-input border-via-300 focus:border-primary"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="identidade" className="text-sm font-medium text-foreground">
              Senha
            </Label>
            <Input
              id="identidade"
              type="password"
              placeholder="senha"
              value={formData.identidadeFuncional}
              onChange={(e) => setFormData(prev => ({ ...prev, identidadeFuncional: e.target.value }))}
              className="bg-input border-via-300 focus:border-primary"
            />
          </div>

          <Button 
            type="submit" 
            className="w-full bg-primary hover:bg-primary/90 text-primary-foreground font-medium py-3"
          >
            login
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

        <div className="mt-6 text-center">
          <p className="text-via-500 text-sm">
            Não tem conta?{" "}
            <Link to="/create-account" className="text-primary hover:underline">
              Criar nova conta
            </Link>
          </p>
        </div>
      </main>

      <Footer />
    </div>
  );
};

export default Login;