import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import morgan from 'morgan';
import dotenv from 'dotenv';
import { createServer } from 'http';
import { Server } from 'socket.io';

dotenv.config();

const app = express();
const httpServer = createServer(app);
const io = new Server(httpServer, {
  cors: { origin: "*" }
});

app.use(helmet());
app.use(cors());
app.use(express.json({ limit: '50mb' }));
app.use(morgan('dev'));

app.get('/', (req, res) => {
  res.json({ 
    success: true,
    message: "✅ Backend 'مدرّس' شغال بنجاح!",
    version: "1.0.0"
  });
});

io.on('connection', (socket) => {
  console.log(`🟢 طالب متصل: ${socket.id}`);

  socket.on('send-message', (data) => {
    console.log('Message:', data);
    socket.emit('receive-message', {
      role: 'assistant',
      content: 'مرحبا! أنا مدرّس. كيف أقدر أساعدك اليوم؟',
      timestamp: new Date().toISOString()
    });
  });

  socket.on('disconnect', () => {
    console.log(`🔴 disconnected: ${socket.id}`);
  });
});

const PORT = process.env.PORT || 5000;

httpServer.listen(PORT, () => {
  console.log(`🚀 Server running on http://localhost:${PORT}`);
  console.log('🎉 جاهز للـ Mobile App و Python Backend');
});