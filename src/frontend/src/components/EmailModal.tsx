import React from "react";
import { X } from "lucide-react";
import { Button } from "@/components/ui/button";

interface EmailModalProps {
  open: boolean;
  email: string;
  onEmailChange: (email: string) => void;
  onSend: () => void;
  onCancel: () => void;
  sending?: boolean;
  sendResult?: string | null;
}

const EmailModal: React.FC<EmailModalProps> = ({
  open,
  email,
  onEmailChange,
  onSend,
  onCancel,
  sending = false,
  sendResult,
}) => {
  if (!open) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/40">
      <div className="bg-white rounded-lg shadow-lg p-6 w-full max-w-sm relative">
        <button className="absolute top-2 right-2 p-1" onClick={onCancel} disabled={sending}>
          <X className="w-5 h-5" />
        </button>
        <h2 className="text-lg font-bold mb-2">Enviar roteiro por e-mail</h2>
        <label className="block text-sm mb-2">E-mail do colaborador</label>
        <input
          type="email"
          className="border rounded px-3 py-2 w-full mb-4"
          placeholder="email@exemplo.com"
          value={email}
          onChange={e => onEmailChange(e.target.value)}
          disabled={sending}
        />
        {sendResult && (
          <div className={`mb-2 text-sm ${sendResult === 'Roteiro enviado com sucesso!' ? 'text-green-600' : 'text-red-600'}`}>{sendResult}</div>
        )}
        <div className="flex gap-2 justify-end">
          <Button variant="ghost" onClick={onCancel} disabled={sending}>Cancelar</Button>
          <Button
            onClick={onSend}
            disabled={sending || !email || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)}
          >
            {sending ? 'Enviando...' : 'Enviar'}
          </Button>
        </div>
      </div>
    </div>
  );
};

export default EmailModal;
