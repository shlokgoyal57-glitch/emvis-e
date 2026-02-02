import { motion } from 'framer-motion'
import Sidebar from './components/Sidebar'
import ChatInterface from './components/ChatInterface'
import TrustPanel from './components/TrustPanel'

function App() {
  return (
    <div className="min-h-screen bg-[#F7F9FC]">
      {/* Left Sidebar */}
      <Sidebar />

      {/* Main Chat Interface */}
      <ChatInterface />

      {/* Right Trust Panel */}
      <TrustPanel />

      {/* Medical Disclaimer Footer */}
      <motion.footer
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1 }}
        className="fixed bottom-0 left-[280px] right-[320px] bg-white/95 backdrop-blur-sm border-t border-[#E2E8F0] py-3 px-6 z-40"
      >
        <p className="text-center text-xs text-[#6B7280]">
          <strong className="text-[#0F4C81]">Medical Disclaimer:</strong> VERITAS-MED provides AI-assisted guidance for informational purposes only.
          This is not a substitute for professional medical advice, diagnosis, or treatment.
          Always seek the advice of your physician or qualified health provider.
        </p>
      </motion.footer>
    </div>
  )
}

export default App
