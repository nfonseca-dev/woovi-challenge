import { StrictMode, Suspense } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Route, Routes } from "react-router";
import { Toaster } from "@/components/ui/sonner";

import "./index.css";
import App from "./App.tsx";

import Login from "./pages/LogIn/index.tsx";
import Signup from "./pages/SignUp/index.tsx";

import { ThemeProvider } from "./components/theme-provider.tsx";

import { Environment, Network, type FetchFunction } from "relay-runtime";
import { RelayEnvironmentProvider } from "react-relay";
import ForgotPassword from "./pages/ForgotPassword/index.tsx";

const HTTP_ENDPOINT = "http://127.0.0.1:8000/graphql";

const fetchGraphQL: FetchFunction = async (request, variables) => {
  const token =
    "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InRlc3RlQGdtYWlsLmNvbSIsImV4cCI6MTc1OTYzMzgzMSwib3JpZ0lhdCI6MTc1OTYzMjAzMX0.proKlfSBcwqwSy5PXUpMyolZ1FP9wefnG2_PjD_B5cs";

  const headers: Record<string, string> = {
    "Content-Type": "application/json",
  };

  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }

  const resp = await fetch(HTTP_ENDPOINT, {
    method: "POST",
    headers,
    body: JSON.stringify({ query: request.text, variables }),
  });
  if (!resp.ok) {
    throw new Error("Response failed.");
  }

  // 4. TRATAMENTO DE ERRO DE AUTORIZAÇÃO (Opcional, mas útil)
  if (resp.status === 401 || resp.status === 403) {
    console.error(
      "Authentication failed or token expired. User should be logged out."
    );
    // Aqui você poderia forçar o logout do usuário ou iniciar um refresh de token.
  }

  if (!resp.ok) {
    throw new Error("Response failed.");
  }
  return await resp.json();
};

const environment = new Environment({
  network: Network.create(fetchGraphQL),
});

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <RelayEnvironmentProvider environment={environment}>
      <ThemeProvider defaultTheme="system" storageKey="vite-ui-theme">
        <Suspense fallback="Loading...">
          <Toaster />
          <BrowserRouter>
            <Routes>
              <Route path="/" element={<App />} />
              <Route path="forgot-password" element={<ForgotPassword />} />
              <Route path="login" element={<Login />} />
              <Route path="signup" element={<Signup />} />
            </Routes>
          </BrowserRouter>
        </Suspense>
      </ThemeProvider>
    </RelayEnvironmentProvider>
  </StrictMode>
);
