#include <iostream>
#include <string>
using namespace std;

// 1. โครงสร้างข้อมูลเพลง (Node)
struct Song {
    string title;   // ชื่อเพลง
    string artist;  // ชื่อศิลปิน
    Song* next;     // ตัวชี้ไปเพลงถัดไป
};

class MusicPlaylist {
private:
    Song* tail;     // เราเก็บ Tail เพื่อให้เข้าถึงทั้งตัวท้ายและตัวหัว (tail->next) ได้ง่าย
    Song* current;  // เก็บสถานะว่า "ตอนนี้กำลังเล่นเพลงไหนอยู่"

public:
    MusicPlaylist() {
        tail = NULL;
        current = NULL;
    }

    // ฟังก์ชันเพิ่มเพลงเข้า Playlist
    void addSong(string title, string artist) {
        Song* newSong = new Song;
        newSong->title = title;
        newSong->artist = artist;

        if (tail == NULL) {
            // กรณีเป็นเพลงแรกในลิสต์
            tail = newSong;
            tail->next = newSong; // ชี้วนเข้าหาตัวเองเป็นวงกลม
            current = newSong;    // ตั้งให้เป็นเพลงปัจจุบันทันที
        } else {
            // กรณีมีเพลงอยู่แล้ว เอาไปต่อท้าย
            newSong->next = tail->next; // ให้เพลงใหม่ชี้ไปที่เพลงแรก (Head)
            tail->next = newSong;       // ให้ Tail ตัวเก่าชี้มาเพลงใหม่
            tail = newSong;             // อัปเดต Tail เป็นเพลงใหม่
        }
        cout << "Added: " << title << " to playlist." << endl;
    }

    // ฟังก์ชันเล่นเพลงปัจจุบัน
    void playCurrent() {
        if (current == NULL) {
            cout << "Playlist is empty!" << endl;
            return;
        }
        cout << "---------------------------" << endl;
        cout << "Now Playing: " << "🎵 " << current->title << " - " << current->artist << endl;
        cout << "---------------------------" << endl;
    }

    // ฟังก์ชันกดข้ามไปเพลงถัดไป (Next)
    void nextTrack() {
        if (current == NULL) return;
        
        cout << "[User pressed Next >>]" << endl;
        current = current->next; // ขยับ Pointer ไปตัวถัดไปง่ายๆ
        playCurrent();
    }

    // ฟังก์ชันแสดงรายชื่อเพลงทั้งหมดในลูป
    void showAllSongs() {
        if (tail == NULL) return;

        Song* temp = tail->next; // เริ่มที่ Head
        cout << "\n--- Current Playlist ---" << endl;
        do {
            cout << (temp == current ? " -> " : "    ") 
                 << temp->title << " (" << temp->artist << ")" << endl;
            temp = temp->next;
        } while (temp != tail->next); // วนจนกลับมาที่เดิม
        cout << "------------------------\n" << endl;
    }
};

int main() {
    MusicPlaylist myPlayer;

    // 1. เพิ่มเพลงเข้า Playlist
    myPlayer.addSong("Shape of You", "Ed Sheeran");
    myPlayer.addSong("Blinding Lights", "The Weeknd");
    myPlayer.addSong("Levitating", "Dua Lipa");

    // 2. แสดงรายการเพลง
    myPlayer.showAllSongs();

    // 3. เริ่มเล่นและทดสอบการกด Next วนลูป
    myPlayer.playCurrent(); // เล่น Shape of You

    myPlayer.nextTrack();   // ข้ามไป Blinding Lights
    myPlayer.nextTrack();   // ข้ามไป Levitating (ตัวสุดท้าย)
    
    // ** จุดสำคัญ: เมื่อ Next จากตัวสุดท้าย จะวนกลับมาตัวแรก **
    myPlayer.nextTrack();   // วนกลับมา Shape of You

    return 0;
}