import { Route, Routes } from "react-router-dom";
import { Chat, Home } from "./pages";

const App = () => {
  return (
    <Routes>
      <Route index element={<Home />} />
      <Route path="/chat" element={<Chat />} />
    </Routes>
  );
};

export default App;
